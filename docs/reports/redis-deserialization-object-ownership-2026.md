# Redis deserialization cleanup violated object-ownership invariants

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://www.zeroday.cloud/blog/redis-cve-2026-25243-deep-dive>) — Emil Lerner / ZeroDay\.cloud · [Canonical JSON](<../../data/reports/redis-deserialization-object-ownership-2026.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Redis could free the same memory twice when loading serialized objects and cleaning up failures\. Code execution was demonstrated at the competition; the vendor limits the affected access to authenticated users with import permission, and wider effects depend on deployment privileges and isolation\. Wiz confirms USD 30,000 for Emil Lerner's entry, with both related defects counted as one award\.

**Organization:** Redis  
**Product:** Redis serialized-object loading

<a id="root-cause"></a>
## What went wrong

Validation and conversion interpreted legacy serialized data differently\. A separate cleanup path could free an object that another part of the program still owned\. The researcher traced ownership through deserialization and failure cleanup to identify both defects\. Each allocation needed to be freed exactly once; accepting an import request did not make its contents trustworthy\.

<a id="bounded-impact"></a>
## What the evidence shows

The researcher demonstrated code execution in the competition\. The vendor confirms possible execution under Redis-process authority for an authenticated user with import permission\. Host or tenant reach depends on deployment privileges and isolation; it is not established for every Redis installation\.

## Defensive lessons

- Make ownership transfer and cleanup responsibility explicit on success and failure paths\.
- Require validators and converters to interpret the same serialized representation consistently\.
- Follow vendor patch guidance; restrict unnecessary import permissions using access controls while remediation is assessed\.

## Award and evidence

**USD 30,000** — competition\_award; single\_competition\_entry; status: awarded.

Evidence level: organizer\_confirmed. One individually identified competition entry\. The organizer uses $; its current rules establish US-dollar notation but concern 2026, not an archived 2025 rules snapshot\. Exact award decision and cash settlement are unknown\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/redis-deserialization-object-ownership-2026.json>).

## Dates

Publication window: within the preferred 12-month window; reviewed as of 2026-10-03.

- **published:** 2026-06-02; precision: day; basis: inferred; source: [CVE-2026-25243: Two Redis RESTORE Bugs Leading to RCE](<https://www.zeroday.cloud/blog/redis-cve-2026-25243-deep-dive>) (source ID: researcher-report). The article displays June 2; 2026 is inferred from its completed May 5, 2026 remediation timeline\.
- **public disclosure:** 2025-12-10; precision: day; basis: explicit; source: [ZeroDay\.cloud vulnerability tracker](<https://www.zeroday.cloud/vulnerability-tracker>) (source ID: competition-tracker). Public competition demonstration; separate from later vendor advisory and technical publication\.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Exact initial report to the vendor is not stated; the tracker dates the competition entry, not vendor receipt\.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** 2026-05-05; precision: day; basis: explicit; source: [Redis 8\.6\.3 security release](<https://github.com/redis/redis/releases/tag/8.6.3>) (source ID: vendor-release). Official Redis 8\.6\.3 release names the CVE\. Researcher also identifies fixed versions in four other maintained series\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** 2025-12-16; precision: day; basis: explicit; source: [ZeroDay\.cloud 2025 individual competition results](<https://www.wiz.io/blog/wiz-zeroday-cloud-hacking-competition-behind-the-scenes>) (source ID: competition-results). Organizer recap confirms the per-entry award; decision and payment dates remain unknown\.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-04T14:25:32Z. Matched Emil Lerner’s $30,000 entry and demonstration date to the organizer’s results and tracker\. Redis’s advisory confirms the authenticated import prerequisite, and its release notes list the fix\. Redis’s product guidance confirms the corrected builds by product\. The 2026 rules give currency context only\.

- The vendor advisory also credits Joseph Surin; the reviewed award names Emil Lerner only, so no reward allocation to the additional credited researcher is inferred\.
- The advisory’s patched-version field still says TBD, while the official 8\.6\.3 release explicitly lists the CVE as fixed; the CNA affected range also excludes 8\.6\.3\.
- The researcher explains double-free mechanisms, while the CNA supplies CWE-122; neither classification is silently substituted for the other\.
- Original vendor-report, award decision and settlement dates remain unknown; June 2 publication year is inferred\.
- Current rules provide explicit USD context but are not the archived 2025 rules\.
- Redis lists fixed OSS/CE releases 6\.2\.22, 7\.2\.14, 7\.4\.9, 8\.2\.6, 8\.4\.3 and 8\.6\.3\. Redis Software has separate fixed builds; the vendor reported Redis Cloud patched at publication\.

## Sources and attribution

- [ZeroDay\.cloud 2025 individual competition results](<https://www.wiz.io/blog/wiz-zeroday-cloud-hacking-competition-behind-the-scenes>) — Nir Ohfeld / Wiz Research; source ID: competition-results; retrieved 2026-12-04T14:25:32Z.
- [ZeroDay\.cloud vulnerability tracker](<https://www.zeroday.cloud/vulnerability-tracker>) — Wiz / ZeroDay\.cloud; source ID: competition-tracker; retrieved 2026-12-04T14:25:32Z.
- [ZeroDay\.cloud current rules: US-dollar denomination](<https://www.zeroday.cloud/rules>) — Wiz; source ID: currency-context; retrieved 2026-12-04T14:25:32Z.
- [CVE-2026-25243: Two Redis RESTORE Bugs Leading to RCE](<https://www.zeroday.cloud/blog/redis-cve-2026-25243-deep-dive>) — Emil Lerner / ZeroDay\.cloud; source ID: researcher-report; retrieved 2026-12-04T14:25:32Z.
- [Redis serialized-value validation advisory GHSA-c8h9-259x-jff4](<https://github.com/redis/redis/security/advisories/GHSA-c8h9-259x-jff4>) — Redis; source ID: vendor-advisory; retrieved 2026-12-04T14:25:32Z.
- [CVE-2026-25243 CNA record](<https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/25xxx/CVE-2026-25243.json>) — Redis / GitHub CNA; source ID: vendor-cve; retrieved 2026-10-02T19:21:00Z.
- [Redis 8\.6\.3 security release](<https://github.com/redis/redis/releases/tag/8.6.3>) — Redis; source ID: vendor-release; retrieved 2026-12-04T14:25:32Z.
- [Redis publishes corrected versions by product](<https://redis.io/blog/security-advisory-cve202623479-cve202625243-cve-2026-25588-cve202625589-cve-2026-23631/>) — Redis; source ID: vendor-product-guidance; retrieved 2026-12-04T14:25:32Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
