# PostgreSQL cryptographic parsing omitted a buffer-capacity check

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://www.zeroday.cloud/blog/postgres-xint>) — Team Xint Code / ZeroDay\.cloud · [Canonical JSON](<../../data/reports/postgresql-pgcrypto-buffer-capacity-validation-2026.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

PostgreSQL's pgcrypto extension did not check that a buffer was large enough before copying key data into it\. The vendor confirms possible code execution as the database's operating-system account, requiring permission to install the extension or supply ciphertext to an existing installation\. The organizer awarded Team Xint Code USD 30,000 for this individual ZeroDay\.cloud 2025 entry\.

**Organization:** PostgreSQL  
**Product:** PostgreSQL pgcrypto extension

<a id="root-cause"></a>
## What went wrong

Cryptographic message parsing used a derived key length to copy data into a fixed-capacity destination without verifying that the destination was large enough\.

<a id="bounded-impact"></a>
## What the evidence shows

The PostgreSQL advisory confirms possible code execution under the database operating-system account\. The vendor CVE record limits the prerequisite to permission to install the extension or supply ciphertext to an existing installation\.

## Defensive lessons

- Validate derived lengths against destination capacity before copying data\.
- Review extension permissions and least-privilege database process identities\.
- Use vendor release evidence to verify remediation rather than replaying an exploit\.
- Use the latest supported minor release for your PostgreSQL branch\. The February 12, 2026 fixes first shipped in 18\.2, 17\.8, 16\.12, 15\.16, and 14\.21\.

## Award and evidence

**USD 30,000** — competition\_award; single\_competition\_entry; status: awarded.

Evidence level: organizer\_confirmed. One entry award, excluding the team’s other database entries\. The results use $; USD denomination is contextualized by the organizer’s current rules, which concern 2026 rather than an archived 2025 rules snapshot\. No conversion or cash-settlement claim is made\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/postgresql-pgcrypto-buffer-capacity-validation-2026.json>).

## Dates

Publication window: within the preferred 12-month window; reviewed as of 2026-10-03.

- **published:** 2026-05-04; precision: day; basis: inferred; source: [CVE-2026-2005: PostgreSQL pgcrypto heap buffer overflow leading to RCE](<https://www.zeroday.cloud/blog/postgres-xint>) (source ID: researcher-report). Displayed May 4; year inferred from the completed 2026 remediation timeline\.
- **public disclosure:** 2025-12-10; precision: day; basis: explicit; source: [ZeroDay\.cloud vulnerability tracker](<https://www.zeroday.cloud/vulnerability-tracker>) (source ID: competition-tracker). Public competition demonstration\. Subsequent CVE/advisory publication and full technical article are separate events\.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. The researcher identifies the December 10–11 event; no exact initial vendor-report date is stated\. The tracker dates the public entry December 10\.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** 2026-02-12; precision: day; basis: explicit; source: [PostgreSQL CVE-2026-2005 security advisory](<https://www.postgresql.org/support/security/CVE-2026-2005/>) (source ID: vendor-advisory). Vendor patch release, not proof of deployment by every customer\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** 2025-12-16; precision: day; basis: explicit; source: [ZeroDay\.cloud 2025 individual competition results](<https://www.wiz.io/blog/wiz-zeroday-cloud-hacking-competition-behind-the-scenes>) (source ID: competition-results). Dated organizer recap announces the exact entry award; decision and transfer dates remain unknown\.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-03T14:10:37Z. Matched Team Xint Code's single PostgreSQL award in the organizer's recap to CVE-2026-2005 in the event tracker\. Rechecked the prerequisites, bounded impact, and fixed branch releases in PostgreSQL's advisory\. Checked the publication timeline separately from the event and award, and verified that the currency-context rules refer to the 2026 contest\. No testing performed\.

- The event demonstration is distinct from the February 12, 2026 vendor advisory and May research article\.
- The source identifies Team Xint Code; no allocation to named individual recipients is established\.
- The article shows May 4 without a year; 2026 is inferred from its explicitly dated remediation timeline\.
- Exact award decision and funds-transfer dates are not reported; December 16 is the dated organizer announcement\.
- Current rules establish program US-dollar notation but are not an archived snapshot of the 2025 rules\.

## Sources and attribution

- [CVE-2026-2005: PostgreSQL pgcrypto heap buffer overflow leading to RCE](<https://www.zeroday.cloud/blog/postgres-xint>) — Team Xint Code / ZeroDay\.cloud; source ID: researcher-report; retrieved 2026-12-03T14:10:37Z.
- [ZeroDay\.cloud 2025 individual competition results](<https://www.wiz.io/blog/wiz-zeroday-cloud-hacking-competition-behind-the-scenes>) — Nir Ohfeld / Wiz Research; source ID: competition-results; retrieved 2026-12-03T14:10:37Z.
- [ZeroDay\.cloud vulnerability tracker](<https://www.zeroday.cloud/vulnerability-tracker>) — Wiz / ZeroDay\.cloud; source ID: competition-tracker; retrieved 2026-12-03T14:10:37Z.
- [ZeroDay\.cloud current rules: US-dollar denomination](<https://www.zeroday.cloud/rules>) — Wiz; source ID: currency-context; retrieved 2026-12-03T14:10:37Z.
- [PostgreSQL CVE-2026-2005 security advisory](<https://www.postgresql.org/support/security/CVE-2026-2005/>) — PostgreSQL; source ID: vendor-advisory; retrieved 2026-12-03T14:10:37Z.
- [CVE-2026-2005 CNA record](<https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/2xxx/CVE-2026-2005.json>) — PostgreSQL CNA / CVE Program; source ID: vendor-cve; retrieved 2026-12-03T14:10:37Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
