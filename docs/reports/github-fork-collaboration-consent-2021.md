# GitHub GraphQL collaboration changes lacked author consent

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) — Teddy Katz · [Canonical JSON](<../../data/reports/github-fork-collaboration-consent-2021.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

One GitHub API allowed collaboration consent to change without the pull-request author's permission\. A base-repository maintainer could consequently gain unauthorized write access to a contributor's branch\. This second finding received its own researcher-reported USD 10,000 award\.

**Organization:** GitHub  
**Product:** GitHub fork collaboration / GraphQL

<a id="root-cause"></a>
## What went wrong

One API path omitted the pull-request-author entitlement required to change collaboration consent\.

<a id="bounded-impact"></a>
## What the evidence shows

A base-repository maintainer could gain unauthorized write access to a contributor branch\. On Enterprise Server, GitHub describes an authenticated repository maintainer and notes that disabling private-repository forking prevents this scenario\.

## Defensive lessons

- Keep collaboration consent separate from ordinary metadata privileges\.
- Enforce identical ownership rules across API implementations\.
- Use a supported, patched GitHub Enterprise Server release\. Required pull-request reviews and status checks can help prevent unauthorized changes from merging, but they do not replace the fix\.

## Award and evidence

**USD 10,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. Separate report and award, initially marked duplicate then reopened after its distinct fix requirement was confirmed\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/github-fork-collaboration-consent-2021.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2021-03-10; precision: day; basis: explicit; source: [Messing with GitHub’s fork collaboration for fun and profit](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) (source ID: primary).
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** 2021-01-24; precision: day; basis: explicit; source: [Messing with GitHub’s fork collaboration for fun and profit](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) (source ID: primary).
- **awarded:** 2021-03-02; precision: day; basis: explicit; source: [Messing with GitHub’s fork collaboration for fun and profit](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) (source ID: primary).
- **fixed:** 2021-01-28; precision: day; basis: explicit; source: [Messing with GitHub’s fork collaboration for fun and profit](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) (source ID: primary). This is the GitHub\.com fix date reported by the researcher\. The first fixed GitHub Enterprise Server releases were 3\.0\.1, 2\.22\.7, 2\.21\.15 and 2\.20\.24 in early March 2021\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-09T14:26:42Z. Rechecked the researcher’s dated disclosure and separate award entries, and matched this CVE to GitHub’s Enterprise Server security notes and first patched versions\.

- Award remains researcher-reported; vendor release notes corroborate the distinct CVE and remediation\.

## Sources and attribution

- [Messing with GitHub’s fork collaboration for fun and profit](<https://blog.teddykatz.com/2021/03/10/fork-collab-abuse.html>) — Teddy Katz; source ID: primary; retrieved 2026-12-09T14:26:42Z.
- [GitHub Enterprise Server 3\.0\.1 security fixes](<https://docs.github.com/en/enterprise-server@3.0/admin/release-notes>) — GitHub; source ID: vendor-release; retrieved 2026-12-09T14:26:42Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
