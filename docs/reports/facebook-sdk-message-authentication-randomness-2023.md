# Facebook SDK message authentication relied on insecure randomness

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://ysamm.com/uncategorized/2026/01/17/math-random-facebook-sdk.html>) — Youssef Sammouda · [Canonical JSON](<../../data/reports/facebook-sdk-message-authentication-randomness-2023.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Facebook’s SDK did not reliably verify that incoming messages were authentic and could render their content as active HTML\. The researcher reported account takeover in a mobile in-app browser, a USD 66,000 award, and a December 2023 fix\. The effect on other sites depended on their framing controls; the result did not apply equally to every SDK integration\.

**Organization:** Meta  
**Product:** Facebook JavaScript SDK and mobile application web content

<a id="root-cause"></a>
## What went wrong

The SDK treated a callback identifier as an authentication secret even though it came from non-cryptographic randomness\. The researcher traced messages from an embedded plugin into the SDK’s handlers and checked how they were authorized\. A separate handler rendered supplied content as active HTML\. Checking the message’s origin alone did not prove that its content was authorized or safe to render\.

<a id="bounded-impact"></a>
## What the evidence shows

The researcher reports script execution and Facebook account takeover under mobile in-app browser conditions\. Impact on an arbitrary embedding site depended on its framing controls\. The article does not establish that every website using the SDK was affected equally\.

## Defensive lessons

- Use cryptographic randomness and context binding for values that authorize message handling\.
- Validate the sender, expected message relationship and permitted operation independently of rendering safety\.
- Keep externally supplied content inert and review embedded-browser permissions as a separate trust boundary\.
- Treat these as defensive design recommendations; the source dates a fix but does not establish the precise vendor patch implementation\.

## Award and evidence

**USD 66,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. One researcher-reported bug bounty, not an event total\. The article uses $; prior official Meta program reporting supplies USD context\. Actual cash settlement is not established\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/facebook-sdk-message-authentication-randomness-2023.json>).

## Dates

Publication window: uncertain original publication date; reviewed as of 2026-10-03.

- **published:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Current archive page displays 2026-01-17\. Original publication versus migration/republication is not established, so this date is not used as a recent disclosure\.
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Earliest public disclosure remains unverified; the current archive header does not resolve it\.
- **reported:** 2023-06-22; precision: day; basis: explicit; source: [Account Takeover in Facebook mobile app due to usage of cryptographically unsecure random number generator and XSS in Facebook JS SDK](<https://ysamm.com/uncategorized/2026/01/17/math-random-facebook-sdk.html>) (source ID: researcher-writeup).
- **awarded:** 2023-06-28; precision: day; basis: explicit; source: [Account Takeover in Facebook mobile app due to usage of cryptographically unsecure random number generator and XSS in Facebook JS SDK](<https://ysamm.com/uncategorized/2026/01/17/math-random-facebook-sdk.html>) (source ID: researcher-writeup).
- **fixed:** 2023-12-15; precision: day; basis: explicit; source: [Account Takeover in Facebook mobile app due to usage of cryptographically unsecure random number generator and XSS in Facebook JS SDK](<https://ysamm.com/uncategorized/2026/01/17/math-random-facebook-sdk.html>) (source ID: researcher-writeup). Researcher timeline explicitly labels this as the vendor fix date\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-16T14:45:22Z. Rechecked the original researcher timeline for the June 2023 submission and award and the December 15 fix\. The current archive header does not establish the first public disclosure date, and the timeline does not verify settlement\.

- Researcher-reported award; no independent vendor confirmation or audited transfer\.
- January 2026 page dates may reflect publication or archive migration; original disclosure is not established\.
- USD normalization uses earlier official program context rather than an award receipt\.

## Related conceptual diagrams

- [Browser messages need separate trust checks](<../diagram-gallery.md#browser-message-authority-boundaries>)

## Sources and attribution

- [Account Takeover in Facebook mobile app due to usage of cryptographically unsecure random number generator and XSS in Facebook JS SDK](<https://ysamm.com/uncategorized/2026/01/17/math-random-facebook-sdk.html>) — Youssef Sammouda; source ID: researcher-writeup; retrieved 2026-12-16T14:45:22Z.
- [Facebook Bug Bounty and BountyCon US-dollar reporting](<https://about.fb.com/ltam/news/2020/02/una-mirada-retrospectiva-a-los-aspectos-mas-destacados-de-bug-bounty-2019/>) — Dan Gurfinkel / Facebook; source ID: currency-context; retrieved 2026-10-02T18:24:00Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
