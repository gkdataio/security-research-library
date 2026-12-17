# Sign in with Apple failed to bind identity claims to the authenticated user

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://bhavukjain.com/blog/2020/05/30/zeroday-signin-with-apple/>) — Bhavuk Jain · [Canonical JSON](<../../data/reports/apple-sign-in-identity-claim-binding-2020.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Sign in with Apple did not reliably check that identity claims belonged to the signed-in user, putting some third-party accounts at risk\. Bhavuk Jain reports a $100,000 payment; he did not test the named third-party applications\. USD is inferred from Apple's May 2019 program documentation, about a year before the May 2020 disclosure\.

**Organization:** Apple  
**Product:** Sign in with Apple

<a id="root-cause"></a>
## What went wrong

Token issuance did not reliably bind identity claims to the authenticated user\. A relying application could receive a cryptographically valid token whose claims did not belong to that user\. Checking the token’s cryptography alone could not establish claim ownership\.

<a id="bounded-impact"></a>
## What the evidence shows

Jain verified that the tokens Apple issued were correctly signed despite carrying an identity claim that did not belong to the signed-in user\. Account takeover remained a possible consequence for apps without additional safeguards; Jain did not test the named apps\.

## Defensive lessons

- Validate identity-claim ownership in addition to token cryptographic validity\.
- Document relying-party assumptions and additional authentication safeguards\.

## Award and evidence

**USD 100,000** — bug\_bounty; single\_report; status: paid.

Evidence level: researcher\_reported. The researcher explicitly reports being paid $100,000 but supplies no currency code or exact settlement date\. USD is contextually inferred from Apple's May 2019 iOS Security guide \(currency-context\), whose Apple Security Bounty table on printed page 87 labels maximum payments in USD\. This source describes the then-existing iOS program and predates the May 2020 disclosure by about one year\. It supplies denomination context only and does not independently establish this individual payment's currency, amount, category or settlement\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/apple-sign-in-identity-claim-binding-2020.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2020-05-30; precision: day; basis: explicit; source: [Sign in with Apple failed to bind identity claims to the authenticated user](<https://bhavukjain.com/blog/2020/05/30/zeroday-signin-with-apple/>) (source ID: primary).
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-17T14:48:44Z. Reread Jain’s May 30, 2020 disclosure for the token validation he demonstrated, the untested third-party impact, and his reported payment\. Apple’s May 2019 iOS Security guide gives program denomination on printed page 87, not payment confirmation\. Neither source establishes when Apple fixed this case\.

- No exact report, fix, or payment date stated
- Researcher says Apple's investigation found no misuse; independent vendor payout confirmation was not retrieved
- USD is inferred from earlier program-level context, not explicitly stated in the individual payment report\. The May 2019 guide does not establish the payment's category or the program wording at payment time\. No conflicting denomination was identified in the reviewed sources\.

## Related conceptual diagrams

- [An identity claim must belong to the user](<../diagram-gallery.md#identity-claim-binding>)

## Sources and attribution

- [Sign in with Apple failed to bind identity claims to the authenticated user](<https://bhavukjain.com/blog/2020/05/30/zeroday-signin-with-apple/>) — Bhavuk Jain; source ID: primary; retrieved 2026-12-17T14:48:44Z.
- [iOS Security, iOS 12\.3, May 2019, printed page 87: denomination context only](<https://www.apple.com/jp/business/site/docs/site/iOS_Security_Guide.pdf>) — Apple; source ID: currency-context; retrieved 2026-12-17T14:48:44Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
