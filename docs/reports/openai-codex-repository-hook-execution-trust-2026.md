# Codex automated Git operations trusted repository hook settings

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/19xxx/CVE-2026-19590.json>) — OpenAI CNA, distributed through the CVE Program · [Canonical JSON](<../../data/reports/openai-codex-repository-hook-execution-trust-2026.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Codex Desktop's automated Git operations could honor repository-local execution settings without applying the intended command-approval checks\. The vendor confirms possible execution with the user's privileges when specially prepared local configuration was preserved; an ordinary Git clone does not preserve it\. ZDI awarded Summoning Team USD 20,000 for this distinct Pwn2Own Berlin entry\.

**Organization:** OpenAI  
**Product:** Codex Desktop

<a id="root-cause"></a>
## What went wrong

Automated repository operations honored repository-local Git hook configuration outside the intended command-approval boundary\.

<a id="bounded-impact"></a>
## What the evidence shows

The vendor confirms possible user-privilege code execution when specially prepared local repository configuration is preserved\. An ordinary Git clone does not preserve that configuration\.

## Defensive lessons

- Treat repository-local execution settings as untrusted input\.
- Apply execution policy to background tooling as well as user-visible agent commands\.

## Award and evidence

**USD 20,000** — competition\_award; single\_competition\_entry; status: awarded.

Evidence level: organizer\_confirmed. The successful second-round entry earned USD 20,000\. The advertised first-round maximum and researcher’s other event entries are not this award\. Event rules explicitly denominate prizes in US currency; cash settlement is unverified\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/openai-codex-repository-hook-execution-trust-2026.json>).

## Dates

Publication window: within the preferred 12-month window; reviewed as of 2026-10-03.

- **published:** 2026-09-01; precision: day; basis: explicit; source: [OpenAI CNA record for CVE-2026-19590](<https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/19xxx/CVE-2026-19590.json>) (source ID: vendor-cna). Vendor-authored technical CNA publication\. ZDI published its advisory on September 10\.
- **public disclosure:** 2026-05-15; precision: day; basis: explicit; source: [Pwn2Own Berlin 2026 daily results](<https://www.zerodayinitiative.com/blog/2026/5/15/pwn2own-berlin-2026-day-two-results>) (source ID: competition-results). Public competition demonstration and result, before technical CNA publication\.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Original submission to the competition organizer is unknown\. ZDI later lists 2026-06-02 as reported to vendor; this is a separate event, not the original submission date\.
- **awarded:** 2026-05-15; precision: day; basis: explicit; source: [Pwn2Own Berlin 2026 daily results](<https://www.zerodayinitiative.com/blog/2026/5/15/pwn2own-berlin-2026-day-two-results>) (source ID: competition-results). Individual-entry award reported in the day’s results\.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. The vendor’s CVE record lists these unaffected desktop versions: macOS 26\.519\.22136, Windows 26\.519\.21041, and Microsoft Store 26\.519\.2081\.0\. This record does not list Codex CLI as affected\. The exact release or deployment date was not established\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** 2026-05-15; precision: day; basis: explicit; source: [Pwn2Own Berlin 2026 daily results](<https://www.zerodayinitiative.com/blog/2026/5/15/pwn2own-berlin-2026-day-two-results>) (source ID: competition-results).
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-12T14:06:32Z. Rechecked the vendor CVE record’s affected and unaffected versions, ZDI’s advisory, and the organizer’s dated result and USD prize rules\. No target testing\.

- Competition award, not an ordinary vendor bounty or a team’s total earnings\.
- Original organizer submission and cash-transfer dates are unknown\.
- Public demonstration, later vendor notification and technical publication are distinct events\.

## Sources and attribution

- [OpenAI CNA record for CVE-2026-19590](<https://github.com/CVEProject/cvelistV5/blob/main/cves/2026/19xxx/CVE-2026-19590.json>) — OpenAI CNA, distributed through the CVE Program; source ID: vendor-cna; retrieved 2026-12-12T14:06:32Z.
- [Pwn2Own Berlin 2026 daily results](<https://www.zerodayinitiative.com/blog/2026/5/15/pwn2own-berlin-2026-day-two-results>) — Dustin Childs / Zero Day Initiative; source ID: competition-results; retrieved 2026-12-12T14:06:32Z.
- [Pwn2Own Berlin 2026 rules](<https://www.zerodayinitiative.com/Pwn2OwnBerlin2026Rules.html>) — Trend Micro Zero Day Initiative; source ID: competition-rules; retrieved 2026-12-12T14:06:32Z.
- [ZDI-26-648 Codex advisory](<https://www.zerodayinitiative.com/advisories/ZDI-26-648/>) — Zero Day Initiative; source ID: zdi-advisory; retrieved 2026-12-12T14:06:32Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
