"""Export reviewed public program activity metadata from local files only."""
from argparse import ArgumentParser
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from source_access import BUGCROWD_SCOPE_HOSTS, require_source_access


ROOT = Path(__file__).resolve().parents[1]
CANONICAL = "data/program-activity.json"
CATALOG = "exports/bugcrowd-programs.json"
OUTPUT = "exports/program-activity.json"
VERSION = "1.0.0"
KINDS = ("crowdstream_disclosure", "program_announcement")
DISCLOSURE_ID = re.compile(r"[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}")
PROGRAM_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def exact_fields(value, expected):
    if not isinstance(value, dict) or set(value) != set(expected):
        raise ValueError(f"Expected exactly these fields: {', '.join(expected)}")


def public_url(value):
    # No query strings, userinfo, snippets, or encoded redirects in public data.
    if not isinstance(value, str) or not re.fullmatch(r"https://[a-z.]+(?:/[A-Za-z0-9_-]+)+/?", value):
        raise ValueError("Expected a plain HTTPS Bugcrowd URL")
    parts = urlsplit(value)
    if parts.netloc not in BUGCROWD_SCOPE_HOSTS:
        raise ValueError("Expected an official Bugcrowd host")
    host = "bugcrowd.com" if parts.netloc == "www.bugcrowd.com" else parts.netloc
    return host, tuple(parts.path.strip("/").split("/"))


def engagement(value):
    host, path = public_url(value)
    if len(path) != 2 or path[0] != "engagements":
        raise ValueError("Expected a public engagement URL")
    return host, path


def evidence_date(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("Expected an ISO calendar date")
    return date.fromisoformat(value)


def build(root=ROOT):
    source = json.loads((root / CANONICAL).read_text(encoding="utf-8"))
    catalog = json.loads((root / CATALOG).read_text(encoding="utf-8"))
    exact_fields(source, ("schema_version", "entries"))
    if source["schema_version"] != VERSION or not isinstance(source["entries"], list):
        raise ValueError("Unsupported program activity input")
    by_url, known_ids = {}, set()
    for item in catalog["programs"]:
        key, ident = engagement(item["program_url"]), item["id"]
        if key in by_url or not isinstance(ident, str) or not PROGRAM_ID.fullmatch(ident) or ident in known_ids:
            raise ValueError("Invalid or ambiguous Bugcrowd catalog identity")
        by_url[key] = ident
        known_ids.add(ident)

    entries, seen = [], set()
    for item in source["entries"]:
        exact_fields(item, ("type", "program_url", "source_url", "published_date", "reviewed_date"))
        kind = item["type"]
        if kind not in KINDS:
            raise ValueError("Unknown program activity type")
        key = engagement(item["program_url"])
        if key not in by_url:
            raise ValueError("Activity does not match an existing Bugcrowd program")
        require_source_access(item["program_url"])
        require_source_access(item["source_url"])
        host, path = public_url(item["source_url"])
        if kind == "crowdstream_disclosure":
            if (
                host != key[0] or len(path) not in (2, 3) or path[0] != "disclosures"
                or not DISCLOSURE_ID.fullmatch(path[1])
            ):
                raise ValueError("Expected a public disclosure permalink on the program's Bugcrowd host")
            # The human-readable slug can change without changing the disclosure.
            source_identity = f"{host}/disclosures/{path[1].lower()}"
        elif host != key[0] or path[:2] != key[1] or len(path) != 4 or path[2] != "announcements":
            raise ValueError("Expected an announcement permalink under the same engagement")
        else:
            source_identity = f"{host}/" + "/".join(path)
        reviewed = evidence_date(item["reviewed_date"])
        published = item["published_date"]
        if published is not None and evidence_date(published) > reviewed:
            raise ValueError("Publication date is after the review date")
        program = by_url[key]
        source_url = f"https://{host}/" + "/".join(path)
        identity = (kind, program, source_identity)
        if identity in seen:
            raise ValueError("Duplicate program activity")
        seen.add(identity)
        ident = "activity-" + sha256("\n".join(identity).encode()).hexdigest()
        entries.append(dict(id=ident, type=kind, program_id=program, source_url=source_url,
                            published_date=published, reviewed_date=item["reviewed_date"]))
    entries.sort(key=lambda row: (row["program_id"], row["type"], row["source_url"]))
    payload = dict(schema_version=VERSION, program_catalog=CATALOG,
                   coverage={kind: {"status": "not_checked", "mode": "manual_review_only"}
                             for kind in KINDS},
                   entries=entries)
    return json.dumps(payload, indent=2, ensure_ascii=False) + "\n"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = args.root / OUTPUT
    expected = build(args.root)
    if args.check:
        if not output.is_file() or output.read_bytes() != expected.encode("utf-8"):
            raise SystemExit(f"{OUTPUT} is out of date")
    else:
        output.write_bytes(expected.encode("utf-8"))


if __name__ == "__main__":
    main()
