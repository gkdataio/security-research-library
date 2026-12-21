# Meta Conversions API Gateway mixed configuration data with executable output

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://ysamm.com/uncategorized/2026/01/13/capig-xss.html>) — Youssef Sammouda · [Canonical JSON](<../../data/reports/meta-conversions-gateway-generated-script-boundary-2025.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Meta's Conversions API Gateway could turn stored configuration data into executable JavaScript because it did not serialize that data safely\. The researcher reports script execution in pages using the output, but the required configuration-write access and broader deployment impact are not fully established\. The researcher assigns a USD 250,000 award specifically to this backend finding, labeled Bug \#2\.

**Organization:** Meta  
**Product:** Conversions API Gateway

<a id="root-cause"></a>
## What went wrong

Configuration values were concatenated into generated JavaScript without context-safe serialization\. Stored data thereby acquired the authority of executable output\.

<a id="bounded-impact"></a>
## What the evidence shows

The researcher reports stored script execution in consuming pages and potential account compromise\. The article does not fully establish configuration-write prerequisites or independently substantiate its broader deployment and employee-system impact claims\.

## Defensive lessons

- Keep configuration data separate from executable source; use context-appropriate serialization and structured interfaces\.
- Treat shared analytics code as part of the consuming application’s trusted computing base\.
- Document configuration-write permissions, downstream consumers and remediation coverage independently; do not infer universal compromise from shared distribution\.

## Award and evidence

**USD 250,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. Only Bug \#2 is represented; Bug \#1 has a distinct award and report identity\. No awards are summed\. The source uses $\. USD is inferred from official 2020 program reporting, five years before this award, rather than an individual payment receipt\. No bonus or settlement is established\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/meta-conversions-gateway-generated-script-boundary-2025.json>).

## Dates

Publication window: uncertain original publication date; reviewed as of 2026-10-03.

- **published:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Current page header is January 13, 2026; a separately indexed 2025 URL also exists\. Original publication versus archive migration or republication is not established\.
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Earliest public disclosure is not established\.
- **reported:** 2024-11-22; precision: day; basis: explicit; source: [Multiple XSS in Meta Conversion API Gateway Leading to Zero-Click Account Takeover](<https://ysamm.com/uncategorized/2026/01/13/capig-xss.html>) (source ID: researcher-writeup). Timeline entry specifically identified as Bug \#2\.
- **awarded:** 2025-01-16; precision: day; basis: explicit; source: [Multiple XSS in Meta Conversion API Gateway Leading to Zero-Click Account Takeover](<https://ysamm.com/uncategorized/2026/01/13/capig-xss.html>) (source ID: researcher-writeup). Timeline entry specifically identified as Bug \#2\.
- **fixed:** 2025-01-03; precision: day; basis: explicit; source: [Multiple XSS in Meta Conversion API Gateway Leading to Zero-Click Account Takeover](<https://ysamm.com/uncategorized/2026/01/13/capig-xss.html>) (source ID: researcher-writeup). Researcher timeline explicitly labels this as Bug \#2 fixed; independent deployment timing and implementation are unverified\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-21T14:18:46Z. Rechecked the researcher article header, the separately labeled Bug \#2 report, fix and award dates, and earlier official Meta program currency context\. Retained the existing bounded technical interpretation; no live testing\.

- Researcher-reported award; neither vendor confirmation of this individual award nor payment settlement was established\.
- USD denomination uses official program context published five years before the award and is not an individual payment audit\.
- Original publication remains unknown; current archive dates must not inflate recency\.
- Only the backend configuration-to-script finding, labeled Bug \#2, is included\. The article also describes a different client-side finding with a separate award\.
- Configuration-write prerequisites, remediation implementation and broad deployment or employee-system consequences are not independently verified\.
- The narrative places investigation of Bug \#2 after reporting Bug \#1, while the labeled timeline dates Bug \#2 first\. Recorded event dates follow the explicit labels; no corrected chronology is inferred\.
- The timeline confirms the researcher’s labeled fix date, not independent validation of deployment or complete remediation\.

## Sources and attribution

- [Multiple XSS in Meta Conversion API Gateway Leading to Zero-Click Account Takeover](<https://ysamm.com/uncategorized/2026/01/13/capig-xss.html>) — Youssef Sammouda; source ID: researcher-writeup; retrieved 2026-12-21T14:18:46Z.
- [Facebook Bug Bounty and BountyCon US-dollar reporting](<https://about.fb.com/ltam/news/2020/02/una-mirada-retrospectiva-a-los-aspectos-mas-destacados-de-bug-bounty-2019/>) — Dan Gurfinkel / Facebook; source ID: currency-context; retrieved 2026-12-21T14:18:46Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
