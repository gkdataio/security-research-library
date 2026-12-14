# GitHub Actions trust depended on invalid repository references

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://blog.teddykatz.com/2021/03/17/github-actions-write-access.html>) — Teddy Katz · [Canonical JSON](<../../data/reports/github-actions-reference-validation-2021.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

GitHub Actions could give an unauthorized workflow access to repository secrets and write permissions because repository references were not checked consistently\. The researcher reports a USD 25,000 award for this finding\.

**Organization:** GitHub  
**Product:** GitHub Actions and GitHub Enterprise Server

<a id="root-cause"></a>
## What went wrong

GitHub checked that a pull request's base reference was a branch when creating it, but not consistently when that reference changed\. Actions relied on that assumption when deciding which workflows could receive repository secrets and write permissions\.

<a id="bounded-impact"></a>
## What the evidence shows

Repository secrets and write authority could become available to an unauthorized workflow\.

## Defensive lessons

- Check that a pull request's base reference identifies a valid branch whenever it changes and before using it to grant workflow privileges\.
- Keep repository secrets confined to explicitly trusted execution contexts\.

## Award and evidence

**USD 25,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. Single finding; the later 2022 follow-up earned USD 7,500 and is excluded\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/github-actions-reference-validation-2021.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2021-03-17; precision: day; basis: explicit; source: [Stealing arbitrary GitHub Actions secrets](<https://blog.teddykatz.com/2021/03/17/github-actions-write-access.html>) (source ID: primary).
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** 2021-02-04; precision: day; basis: explicit; source: [Stealing arbitrary GitHub Actions secrets](<https://blog.teddykatz.com/2021/03/17/github-actions-write-access.html>) (source ID: primary).
- **awarded:** 2021-03-03; precision: day; basis: explicit; source: [Stealing arbitrary GitHub Actions secrets](<https://blog.teddykatz.com/2021/03/17/github-actions-write-access.html>) (source ID: primary).
- **fixed:** 2021-03-02; precision: day; basis: explicit; source: [Stealing arbitrary GitHub Actions secrets](<https://blog.teddykatz.com/2021/03/17/github-actions-write-access.html>) (source ID: primary). GitHub Enterprise Server 3\.0\.1 fixed the issue on March 2, 2021\. GitHub’s CVE record confirms the fixed version\. The researcher reports an earlier GitHub\.com fix in February without an exact final date\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-14T14:44:02Z. Rechecked Teddy Katz’s report and GitHub’s CVE record for identity, historical affected versions, and remediation\. The award and its date come from the researcher\. No testing performed\.

- GitHub confirms an affected release candidate pair and Enterprise Server 3\.0\.0; version 3\.0\.1 is the historical fix, not a current upgrade recommendation\.
- The vendor record confirms exposure of Actions secrets but does not establish the extent of actual use or independently verify the researcher-reported award or payment\.

## Related conceptual diagrams

- [Approval stays attached to the reviewed version](<../diagram-gallery.md#approval-version-integrity>)

## Sources and attribution

- [Stealing arbitrary GitHub Actions secrets](<https://blog.teddykatz.com/2021/03/17/github-actions-write-access.html>) — Teddy Katz; source ID: primary; retrieved 2026-10-02T14:39:00Z.
- [GitHub CNA record for CVE-2021-22862](<https://github.com/CVEProject/cvelistV5/blob/main/cves/2021/22xxx/CVE-2021-22862.json>) — GitHub CNA, distributed through the CVE Program; source ID: vendor-cna; retrieved 2026-12-14T14:44:02Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
