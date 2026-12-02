"""Offline checks for the program activity data contract."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from export_program_activity import build, CANONICAL, CATALOG, OUTPUT


class ProgramActivityTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        for folder in ("exports", "data"):
            (self.root / folder).mkdir()
        self.program = "https://bugcrowd.com/engagements/example"
        self.catalog = [{"id": "test-program", "program_url": self.program}]
        self.disclosure = dict(type="crowdstream_disclosure", program_url=self.program,
                               source_url="https://bugcrowd.com/disclosures/00000000-0000-0000-0000-000000000001/example-disclosure",
                               published_date=None, reviewed_date="2026-12-02")
        self.announcement = dict(type="program_announcement", program_url=self.program,
                                 source_url=self.program + "/announcements/example-id",
                                 published_date="2026-11-30", reviewed_date="2026-12-02")

    def prepare(self, entries):
        for path, data in ((CANONICAL, {"schema_version": "1.0.0", "entries": entries}),
                           (CATALOG, {"programs": self.catalog})):
            (self.root / path).write_text(json.dumps(data), encoding="utf-8")

    def export(self, entries):
        self.prepare(entries)
        return build(self.root)

    def test_exact_join_and_deterministic_order(self):
        a = json.loads(self.export([self.announcement, self.disclosure]))
        b = self.export([self.disclosure, self.announcement])
        self.assertEqual(a, json.loads(b))
        self.assertEqual(["test-program", "test-program"], [row["program_id"] for row in a["entries"]])
        self.assertIsNone(a["entries"][0]["published_date"])
        self.assertEqual("not_checked", a["coverage"]["program_announcement"]["status"])

    def test_review_date_does_not_change_identity(self):
        first = json.loads(self.export([self.announcement]))["entries"][0]
        later = json.loads(self.export([dict(self.announcement, reviewed_date="2026-12-03")]))["entries"][0]
        self.assertEqual(first["id"], later["id"])

    def test_disclosure_slug_does_not_change_identity(self):
        first = json.loads(self.export([self.disclosure]))["entries"][0]
        changed = dict(self.disclosure, source_url=self.disclosure["source_url"].rsplit("/", 1)[0] + "/updated")
        later = json.loads(self.export([changed]))["entries"][0]
        self.assertEqual(first["id"], later["id"])
        self.assertEqual(changed["source_url"], later["source_url"])
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.export([self.disclosure, changed])

    def test_rejects_integrity_errors(self):
        bad_sets = [
            [dict(self.disclosure, program_url=self.program + "-similar")],
            [dict(self.announcement, source_url=self.announcement["source_url"].replace("/example/", "/other/"))],
            [dict(self.disclosure, source_url="https://example.com/disclosures/fake")],
            [dict(self.disclosure, source_url="https://bugcrowd.com/crowdstream")],
            [dict(self.disclosure, source_url=self.disclosure["source_url"] + "?secret=example")],
            [dict(self.disclosure, source_url=self.disclosure["source_url"] + "#fragment")],
            [dict(self.announcement, published_date="2026-12-03")],
            [dict(self.announcement, published_date="2026-11-31")],
            [dict(self.disclosure, reward="not allowed")],
            [self.disclosure, dict(self.disclosure, source_url=self.disclosure["source_url"] + "/")],
        ]
        for entries in bad_sets:
            with self.subTest(entries=entries), self.assertRaises(ValueError):
                self.export(entries)

    def test_rejects_excluded_and_ambiguous_engagements(self):
        blocked = "https://bugcrowd.com/engagements/fmshrc-vdp"
        self.catalog.append({"id": "blocked", "program_url": blocked})
        with self.assertRaisesRegex(ValueError, "excluded"):
            self.export([dict(self.disclosure, program_url=blocked)])
        self.catalog.append({"id": "duplicate", "program_url": self.program + "/"})
        with self.assertRaisesRegex(ValueError, "ambiguous"):
            self.export([])

    def test_checked_in_export_and_cli_stale_detection(self):
        self.assertEqual(build().encode(), (ROOT / OUTPUT).read_bytes())
        expected = self.export([])
        cli = [sys.executable, str(ROOT / "scripts/export_program_activity.py"), "--root", str(self.root)]
        self.assertNotEqual(0, subprocess.run(cli + ["--check"], capture_output=True).returncode)
        subprocess.run(cli, check=True)
        self.assertEqual(expected.encode(), (self.root / OUTPUT).read_bytes())
        subprocess.run(cli + ["--check"], check=True)
