# PostgreSQL extension estimator trusted an unchecked input type

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://www.postgresql.org/support/security/CVE-2026-2004/>) — PostgreSQL · [Canonical JSON](<../../data/reports/postgresql-extension-input-type-validation-2026.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

PostgreSQL's intarray extension did not check that input had the type its native code expected\. The vendor confirms possible code execution as the database's operating-system account, requiring permission to install the extension or an existing installation plus object-creation permission\. Wiz confirms a USD 30,000 award for Daniel Firer's competition entry and maps it to CVE-2026-2004\.

**Organization:** PostgreSQL  
**Product:** PostgreSQL intarray extension

<a id="root-cause"></a>
## What went wrong

The extension’s selectivity estimator did not check that input had the type it expected\. Native extension code running with database-process privileges then relied on that unchecked type\. This broke the contract between objects an authorized database user could create and the extension code that handled them\.

<a id="bounded-impact"></a>
## What the evidence shows

The vendor confirms possible code execution as the database operating-system account\. A user needed permission to install the vulnerable extension, or an existing installation plus object-creation permission\. The public sources do not establish a universal unauthenticated or cross-tenant compromise\.

## Defensive lessons

- Validate input types at extension boundaries before applying native-code assumptions\.
- Review extension installation and object-creation privileges together; either permission in isolation can hide the relevant trust boundary\.
- Verify the vendor’s fixed releases and keep the database process identity limited to necessary resources\.
- Use the latest supported minor release for your PostgreSQL branch\. The February 12, 2026 fixes first shipped in 18\.2, 17\.8, 16\.12, 15\.16, and 14\.21\.

## Award and evidence

**USD 30,000** — competition\_award; single\_competition\_entry; status: awarded.

Evidence level: organizer\_confirmed. One individually identified competition entry\. The organizer uses $; its current rules establish US-dollar notation but concern 2026, not an archived 2025 rules snapshot\. Exact award decision and cash settlement are unknown\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/postgresql-extension-input-type-validation-2026.json>).

## Dates

Publication window: within the preferred 12-month window; reviewed as of 2026-10-03.

- **published:** 2026-02-12; precision: day; basis: explicit; source: [CVE-2026-2004 PostgreSQL CNA record](<https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/2xxx/CVE-2026-2004.json>) (source ID: vendor-cve). Publication of the vendor CNA record; no separate detailed researcher article was established\.
- **public disclosure:** 2025-12-10; precision: day; basis: explicit; source: [ZeroDay\.cloud vulnerability tracker](<https://www.zeroday.cloud/vulnerability-tracker>) (source ID: competition-tracker). Public competition demonstration; separate from later vendor advisory and technical publication\.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Exact initial report to the vendor is not stated; the tracker dates the competition entry, not vendor receipt\.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** 2026-02-12; precision: day; basis: explicit; source: [PostgreSQL CVE-2026-2004 security advisory](<https://www.postgresql.org/support/security/CVE-2026-2004/>) (source ID: vendor-advisory). Vendor release date for PostgreSQL 18\.2, 17\.8, 16\.12, 15\.16 and 14\.21; individual deployment dates remain unknown\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** 2025-12-16; precision: day; basis: explicit; source: [ZeroDay\.cloud 2025 individual competition results](<https://www.wiz.io/blog/wiz-zeroday-cloud-hacking-competition-behind-the-scenes>) (source ID: competition-results). Organizer recap confirms the per-entry award; decision and payment dates remain unknown\.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-03T14:10:37Z. Matched Daniel Firer's single PostgreSQL award in the organizer's recap to CVE-2026-2004 in the event tracker\. Rechecked the prerequisites, bounded impact, and fixed branch releases in PostgreSQL's advisory\. Checked the publication timeline separately from the event and award, and verified that the currency-context rules refer to the 2026 contest\. No testing performed\.

- The technical basis is the vendor advisory, not a detailed researcher walkthrough; discovery reasoning beyond that evidence is unknown\.
- The December competition demonstration, February advisory publication, award announcement and unknown payment date are distinct events\.
- Current rules provide explicit USD context but are not the archived 2025 rules\.

## Sources and attribution

- [ZeroDay\.cloud 2025 individual competition results](<https://www.wiz.io/blog/wiz-zeroday-cloud-hacking-competition-behind-the-scenes>) — Nir Ohfeld / Wiz Research; source ID: competition-results; retrieved 2026-12-03T14:10:37Z.
- [ZeroDay\.cloud vulnerability tracker](<https://www.zeroday.cloud/vulnerability-tracker>) — Wiz / ZeroDay\.cloud; source ID: competition-tracker; retrieved 2026-12-03T14:10:37Z.
- [ZeroDay\.cloud current rules: US-dollar denomination](<https://www.zeroday.cloud/rules>) — Wiz; source ID: currency-context; retrieved 2026-12-03T14:10:37Z.
- [PostgreSQL CVE-2026-2004 security advisory](<https://www.postgresql.org/support/security/CVE-2026-2004/>) — PostgreSQL; source ID: vendor-advisory; retrieved 2026-12-03T14:10:37Z.
- [CVE-2026-2004 PostgreSQL CNA record](<https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/2xxx/CVE-2026-2004.json>) — PostgreSQL CNA / CVE Program; source ID: vendor-cve; retrieved 2026-12-03T14:10:37Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
