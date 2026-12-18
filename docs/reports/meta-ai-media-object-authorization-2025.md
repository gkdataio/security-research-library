# Meta AI media access lacked object-ownership authorization

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://www.appsecure.security/blog/meta-ai-prompt-and-genertaed-content-leakage-technical-analysis>) — Sandeep / AppSecure · [Canonical JSON](<../../data/reports/meta-ai-media-object-authorization-2025.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Meta AI's media-editing feature checked that a user was signed in without checking that the requested media belonged to them\. A two-user demonstration revealed another user's original prompt and generated media\. The researcher reports a USD 10,000 award; broader harvesting was a potential consequence, and the reproduced vendor response says it found no evidence of abuse\.

**Organization:** Meta  
**Product:** Meta AI media editing

<a id="root-cause"></a>
## What went wrong

Authentication established a caller but did not bind the requested media object to that caller\. The researcher’s two-user comparison exposed this distinction between feature access and content authority\.

<a id="bounded-impact"></a>
## What the evidence shows

The demonstration disclosed another user’s original prompt and generated media\. Broader data harvesting was potential impact; the reproduced vendor response reports no evidence of abuse\.

## Defensive lessons

- Check that the signed-in user is allowed to access the underlying media, including during editing and when returning derived content\.
- Record temporary mitigation separately from confirmation of the full fix\. AppSecure dates those milestones to January 24 and April 24, 2025, respectively, but does not establish when the full fix was deployed\.

## Award and evidence

**USD 10,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported\_with\_vendor\_quote. The researcher explicitly states USD and reproduces the vendor award decision\. Settlement is unverified\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/meta-ai-media-object-authorization-2025.json>).

## Dates

Publication window: uncertain original publication date; reviewed as of 2026-10-03.

- **published:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Page is labeled Updated July 16, 2025; original publication is unknown\.
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. First public disclosure is not established; article update date is July 16, 2025\.
- **reported:** 2024-12-26; precision: day; basis: explicit; source: [Meta AI prompts and generated content: technical analysis](<https://www.appsecure.security/blog/meta-ai-prompt-and-genertaed-content-leakage-technical-analysis>) (source ID: researcher-writeup).
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Full fix confirmed April 24, 2025; deployment date is not separately established\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** 2025-01-24; precision: day; basis: explicit; source: [Meta AI prompts and generated content: technical analysis](<https://www.appsecure.security/blog/meta-ai-prompt-and-genertaed-content-leakage-technical-analysis>) (source ID: researcher-writeup). Timeline labels this a temporary fix\.

## Verification limits

Reviewed: 2026-12-18T14:08:51Z. Reread AppSecure’s public account and the vendor response it reproduces\. Checked the two-user demonstration, separate temporary and full-fix milestones, and the USD 10,000 award\. The article’s update label does not date the initial disclosure\.

- Vendor wording is researcher-published, not independent vendor confirmation\.
- An updated date does not establish original publication\. Full-fix confirmation does not establish deployment timing\.
- Cash receipt is not established\.
- The article attributes remediation to ownership checks but does not supply an independently reviewed patch\.

## Sources and attribution

- [Meta AI prompts and generated content: technical analysis](<https://www.appsecure.security/blog/meta-ai-prompt-and-genertaed-content-leakage-technical-analysis>) — Sandeep / AppSecure; source ID: researcher-writeup; retrieved 2026-12-18T14:08:51Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
