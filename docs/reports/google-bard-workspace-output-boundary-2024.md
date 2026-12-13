# Bard Workspace integration weakened output-data boundaries

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://depi.security/blog/20240304-google-hack-50000/>) — Roni Carta · [Canonical JSON](<../../data/reports/google-bard-workspace-output-boundary-2024.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Bard's Workspace integration could disclose connected email content through generated output\. Researchers demonstrated this with a controlled account and report a USD 20,000 base award for the finding\. That award covers one finding within a broader article\.

**Organization:** Google  
**Product:** Bard Workspace integration

<a id="root-cause"></a>
## What went wrong

Generated content and browser output restrictions did not maintain the intended boundary around connected Workspace data\.

<a id="bounded-impact"></a>
## What the evidence shows

The researchers demonstrated disclosure of email content from a controlled account\.

## Defensive lessons

- Independently constrain external destinations for sensitive model output\.
- Review connector data access and rendering as a single end-to-end trust boundary\.

## Award and evidence

**USD 20,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. Records the individual base award, not the article’s USD 50,000 aggregate\. A USD 1,337 event bonus for this finding is stated separately\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/google-bard-workspace-output-boundary-2024.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2024-03-04; precision: day; basis: explicit; source: [We Hacked Google A\.I\. for $50,000](<https://depi.security/blog/20240304-google-hack-50000/>) (source ID: primary).
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-13T14:26:21Z. Rechecked the original researcher account for the publication date, controlled-account demonstration, and individual award\. No testing performed\.

- The $20,000 base award and separate $1,337 event bonus are researcher-reported\. The article’s $50,000 headline is the team’s total across findings, not the award for this case\. Cash settlement is unverified\.
- The account describes disclosure in a controlled demonstration, not access to other users’ data in the wild\. The source does not establish what Google changed or when\.

## Sources and attribution

- [We Hacked Google A\.I\. for $50,000](<https://depi.security/blog/20240304-google-hack-50000/>) — Roni Carta; source ID: primary; retrieved 2026-10-02T14:39:00Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
