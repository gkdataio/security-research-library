# GitHub fork collaboration applied inconsistent authorization

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) — Teddy Katz · [Canonical JSON](<../../data/reports/github-fork-collaboration-authorization-2021.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

GitHub checked fork-collaboration permissions differently when a setting was created and when it was changed\. This could give an unauthorized user write access to affected public forks\. The researcher reports a USD 20,000 award for this first finding in the article\.

**Organization:** GitHub  
**Product:** GitHub fork collaboration

<a id="root-cause"></a>
## What went wrong

Permission checks differed between creation and modification of the same collaboration setting\.

<a id="bounded-impact"></a>
## What the evidence shows

An unauthorized user could obtain write access to affected public forks\. For Enterprise Server, GitHub identified authentication and the ability to fork the repository as prerequisites\.

## Defensive lessons

- Centralize entitlement checks across mutation paths\.
- Verify that only an authorized owner can grant collaboration privileges\.
- Use a supported, patched GitHub Enterprise Server release\. Required pull-request reviews and status checks can help prevent unauthorized changes from merging, but they do not replace the fix\.

## Award and evidence

**USD 20,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. First report only; the separately awarded CVE-2021-22863 is a different record\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/github-fork-collaboration-authorization-2021.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2021-03-10; precision: day; basis: explicit; source: [Messing with GitHub’s fork collaboration for fun and profit](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) (source ID: primary).
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** 2021-01-22; precision: day; basis: explicit; source: [Messing with GitHub’s fork collaboration for fun and profit](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) (source ID: primary).
- **awarded:** 2021-03-02; precision: day; basis: explicit; source: [Messing with GitHub’s fork collaboration for fun and profit](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) (source ID: primary).
- **fixed:** 2021-01-27; precision: day; basis: explicit; source: [Messing with GitHub’s fork collaboration for fun and profit](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) (source ID: primary). This is the GitHub\.com fix date reported by the researcher\. The first fixed GitHub Enterprise Server releases were 3\.0\.1, 2\.22\.7, 2\.21\.15 and 2\.20\.24 in early March 2021\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-09T14:26:42Z. Rechecked the researcher’s dated disclosure and separate award entries, and matched this CVE to GitHub’s Enterprise Server security notes and first patched versions\.

- Award is reported by the cited source; cash settlement is not independently audited\.

## Sources and attribution

- [Messing with GitHub’s fork collaboration for fun and profit](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) — Teddy Katz; source ID: primary; retrieved 2026-12-09T14:26:42Z.
- [GitHub Enterprise Server 3\.0\.1 security fixes](<https://docs.github.com/en/enterprise-server@3.0/admin/release-notes>) — GitHub; source ID: vendor-release; retrieved 2026-12-09T14:26:42Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
