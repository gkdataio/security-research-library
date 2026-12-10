# Safari origin confusion undermined stored media permissions

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://www.ryanpickren.com/webcam-hacking-overview>) — Ryan Pickren · [Canonical JSON](<../../data/reports/apple-safari-media-permission-origin-confusion-2020.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Safari could apply a website's existing camera and microphone permissions to the wrong website context\. Ryan Pickren reports a USD 75,000 award for the combined findings, rather than a separate award for each bug\.

**Organization:** Apple  
**Product:** Safari media permissions

<a id="root-cause"></a>
## What went wrong

URL parsing, origin identity, and secure-context decisions were inconsistent with the identity used for stored permissions\. Defensive design should use one coherent origin model across permission enforcement\.

<a id="bounded-impact"></a>
## What the evidence shows

Pickren demonstrated camera access in a browser that had already granted media permission to a trusted site\. The permission error could also affect microphone access; the demonstration does not establish access without a prior grant\.

## Defensive lessons

- Use one consistent definition of a website’s origin when checking stored permissions\.
- Invalidate stored permission when the trust context changes\.
- Apple documented fixes for the three listed vulnerabilities in Safari 13\.0\.5\. Use a currently supported, updated release\.

## Award and evidence

**USD 75,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. One award for the reported vulnerability chain, not this amount per CVE\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/apple-safari-media-permission-origin-confusion-2020.json>).

## Dates

Publication window: uncertain original publication date; reviewed as of 2026-10-03.

- **published:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. The primary researcher page does not supply a publication date; no exact date is inferred\.
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** 2020-01-28; precision: day; basis: explicit; source: [Apple security release advisory](<https://support.apple.com/en-sa/103780>) (source ID: source-2). Safari 13\.0\.5 vendor release date; the advisory entry was added February 6\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-10T14:18:52Z. Re-read Ryan Pickren’s published overview and Apple’s Safari 13\.0\.5 security advisory\. Checked the three CVEs, release timing, prior permission in the demonstration, and researcher-reported award\. No target testing performed\.

- One reported chain, not a $75,000 award for each CVE
- Broader project found seven bugs; source attributes this award to the camera exploit
- The researcher's page has no explicit publication date
- Publication date is unknown in the primary source, so recency is explicitly uncertain\.

## Sources and attribution

- [Safari origin confusion undermined stored media permissions](<https://www.ryanpickren.com/webcam-hacking-overview>) — Ryan Pickren; source ID: primary; retrieved 2026-12-10T14:18:52Z.
- [Apple security release advisory](<https://support.apple.com/en-sa/103780>) — Apple; source ID: source-2; retrieved 2026-12-10T14:18:52Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
