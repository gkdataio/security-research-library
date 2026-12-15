# YouTube and Pixel Recorder exposed cross-product identity links

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://brutecat.com/articles/leaking-youtube-emails/>) — Arvin Shivram and Nathan · [Canonical JSON](<../../data/reports/youtube-pixel-recorder-identity-privacy-2025.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

YouTube and Pixel Recorder exposed links between identities that could reveal private email addresses associated with YouTube users\. The researchers reported the exposure, but did not establish a mass breach\. For the same report, they describe two awards totaling USD 10,633\. They confirmed both issues were fixed by February 9, 2025; the exact fix dates are unknown\.

**Organization:** Google  
**Product:** YouTube and Pixel Recorder

<a id="root-cause"></a>
## What went wrong

Privacy checks did not prevent identifiers and email fields exposed by separate products from being linked\. This weakened the separation between a public YouTube identity and private contact details\.

<a id="bounded-impact"></a>
## What the evidence shows

Researchers reported that private email addresses associated with YouTube users could be revealed\. No mass breach is established\.

## Defensive lessons

- Treat cross-product identifiers as sensitive correlation data\.
- Check whether the requester is allowed to see each identity field before returning it\.
- Verify remediation across every affected component\.

## Award and evidence

**USD 10,633** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. One report: December 3 entry explicitly says it returned for additional reward consideration\. Headline rounds to $10,000\. Exact arithmetic is $10,633\. USD uses Google web VRP denomination documented by google-usd-context\. Awarded, not confirmed paid\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/youtube-pixel-recorder-identity-privacy-2025.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2025-02-12; precision: day; basis: explicit; source: [Leaking the email of any YouTube user for $10,000](<https://brutecat.com/articles/leaking-youtube-emails/>) (source ID: primary).
- **public disclosure:** 2025-02-12; precision: day; basis: explicit; source: [Leaking the email of any YouTube user for $10,000](<https://brutecat.com/articles/leaking-youtube-emails/>) (source ID: primary).
- **reported:** 2024-09-15; precision: day; basis: explicit; source: [Leaking the email of any YouTube user for $10,000](<https://brutecat.com/articles/leaking-youtube-emails/>) (source ID: primary).
- **awarded:** 2024-12-12; precision: day; basis: explicit; source: [Leaking the email of any YouTube user for $10,000](<https://brutecat.com/articles/leaking-youtube-emails/>) (source ID: primary). Final additional award; initial award was November 5, 2024\.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Researcher confirmed both components fixed on February 9, 2025; actual deployment date is not supplied\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-15T14:41:45Z. Rechecked the original researcher timeline: two award decisions concerned the same report, the researchers confirmed both issues fixed on February 9, and the report went public on February 12, 2025\. The timeline does not establish cash settlement\.

- Award evidence is not an independently audited cash receipt\.
- The source uses dollar notation, with USD established from Google program context\.
- No public report ID, recipient split, or exact fix-deployment date is provided\.
- Separate from the March 2025 creator-metadata report and its USD 20,000 award\.

## Sources and attribution

- [Leaking the email of any YouTube user for $10,000](<https://brutecat.com/articles/leaking-youtube-emails/>) — Arvin Shivram and Nathan; source ID: primary; retrieved 2026-12-15T14:41:45Z.
- [Google and Alphabet VRP reward-denomination announcement, July 11, 2024](<https://bughunters.google.com/blog/increasing-google-alphabet-vrp-rewards-up-to-151515>) — Sam Erb and Krzysztof Kotowicz / Google; source ID: google-usd-context; retrieved 2026-10-02T15:14:47Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
