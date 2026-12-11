# iCloud sharing consent and Safari trust boundaries failed together

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://www.ryanpickren.com/safari-uxss>) — Ryan Pickren · [Canonical JSON](<../../data/reports/apple-icloud-sharing-consent-safari-origin-boundary-2022.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Permission to open shared iCloud content could remain valid after that content changed, and Safari did not consistently keep website permissions separate\. Ryan Pickren reports a USD 100,500 award for the combined findings, rather than a separate award for each bug\.

**Organization:** Apple  
**Product:** iCloud Sharing and Safari

<a id="root-cause"></a>
## What went wrong

Consent to open shared content remained effective after material content changes, and cross-application trust handling failed to preserve browser isolation\. Review whether persisted consent remains valid as shared resources evolve\.

<a id="bounded-impact"></a>
## What the evidence shows

Pickren demonstrated camera access across website trust boundaries\. The broader research also discussed microphone and local-file exposure; that does not establish that either was demonstrated in the camera case\. Apple lists CVE-2021-30861 in Safari 15 for Big Sur and Catalina \(September 20, 2021\) and macOS Monterey 12\.0\.1 \(October 25, 2021\)\. It lists CVE-2021-30975 in macOS Monterey 12\.1 \(December 13, 2021\)\. These are historical release dates for the named fixes, not a fix date for the whole set of findings\.

## Defensive lessons

- Use one coherent origin model for permission enforcement\.
- Invalidate persistent consent when the underlying resource or trust context materially changes\.

## Award and evidence

**USD 100,500** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. One award for the reported vulnerability chain, not this amount per CVE\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/apple-icloud-sharing-consent-safari-origin-boundary-2022.json>).

## Dates

Publication window: uncertain original publication date; reviewed as of 2026-10-03.

- **published:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. The primary researcher page does not supply a publication date; no exact date is inferred\.
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** 2021-07; precision: month; basis: explicit; source: [iCloud sharing consent and Safari trust boundaries failed together](<https://www.ryanpickren.com/safari-uxss>) (source ID: primary).
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-11T14:56:40Z. Reread Pickren’s public account and matched the two named CVEs to Apple’s historical release bulletins\. No target testing\.

- One award for a reported chain; not a separate award per CVE
- Broader research included four bugs, only two used for the camera demonstration
- Pickren says all issues were patched by early 2022\. Apple’s release dates cover the two named CVEs only; an exact set-wide fix date and a payment date are not established\.
- Publication date is unknown in the primary source, so recency is explicitly uncertain\.

## Sources and attribution

- [iCloud sharing consent and Safari trust boundaries failed together](<https://www.ryanpickren.com/safari-uxss>) — Ryan Pickren; source ID: primary; retrieved 2026-12-11T14:56:40Z.
- [Apple security release advisory](<https://support.apple.com/en-us/103237>) — Apple; source ID: source-2; retrieved 2026-10-02T14:43:00Z.
- [Apple security release advisory](<https://support.apple.com/en-us/103236>) — Apple; source ID: source-3; retrieved 2026-12-11T14:56:40Z.
- [Apple security content of macOS Monterey 12\.1](<https://support.apple.com/en-us/102874>) — Apple; source ID: apple-monterey-12-1; retrieved 2026-12-11T14:56:40Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
