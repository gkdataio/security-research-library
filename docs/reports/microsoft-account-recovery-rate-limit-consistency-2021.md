# Microsoft account recovery lacked consistent attempt-limit enforcement

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://thezerohack.com/how-i-might-have-hacked-any-microsoft-account>) — Laxman Muthiyah · [Canonical JSON](<../../data/reports/microsoft-account-recovery-rate-limit-consistency-2021.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Microsoft account recovery did not consistently enforce attempt limits during simultaneous verification activity\. The researcher reports potential account takeover, but says Microsoft rated it Important because practical exploitation required substantial resources\. He reports a USD 50,000 award and payment\.

**Organization:** Microsoft  
**Product:** Microsoft account recovery

<a id="root-cause"></a>
## What went wrong

Recovery controls did not enforce attempt limits consistently across simultaneous verification operations\. Defensive reviews should verify atomic, account-bound limits and consistent treatment of recovery and multifactor checks\.

<a id="bounded-impact"></a>
## What the evidence shows

The finding could have allowed account takeover\. The researcher says Microsoft classified it as elevation of privilege involving multifactor authentication bypass and rated it Important rather than Critical because of the complexity\.

## Defensive lessons

- Bind recovery attempts and verification state to the intended account\.
- Use atomic security counters and test concurrent state transitions locally\.

## Award and evidence

**USD 50,000** — bug\_bounty; single\_report; status: paid.

Evidence level: researcher\_reported. Researcher says the bounty was received on February 9, 2021; that is the payment date, not a separately confirmed award-decision date\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/microsoft-account-recovery-rate-limit-consistency-2021.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2021-03-02; precision: day; basis: explicit; source: [Original publication archive](<https://thezerohack.com/digital-marketing>) (source ID: source-2). Original publication date preserved by the author’s archive; current article header is a later update\.
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** 2020-11; precision: month; basis: explicit; source: [Microsoft account recovery lacked consistent attempt-limit enforcement](<https://thezerohack.com/how-i-might-have-hacked-any-microsoft-account>) (source ID: primary).
- **paid:** 2021-02-09; precision: day; basis: explicit; source: [Microsoft account recovery lacked consistent attempt-limit enforcement](<https://thezerohack.com/how-i-might-have-hacked-any-microsoft-account>) (source ID: primary).
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-13T14:26:21Z. Rechecked the researcher’s report and archive for Microsoft’s reported severity decision, patch month, payment date, and original publication\. No testing performed\.

- The author’s archive lists publication on March 2, 2021; the current article shows a December 6, 2024 update\. The researcher reports receiving approval to publish on March 1, 2021\.
- The researcher reports the November 2020 patch and payment through HackerOne\. The sources do not independently verify the transfer or identify what Microsoft changed in the patch\.

## Related conceptual diagrams

- [Recovery must preserve account ownership](<../diagram-gallery.md#account-recovery-challenge-lifecycle>)

## Sources and attribution

- [Microsoft account recovery lacked consistent attempt-limit enforcement](<https://thezerohack.com/how-i-might-have-hacked-any-microsoft-account>) — Laxman Muthiyah; source ID: primary; retrieved 2026-10-02T14:43:00Z.
- [Original publication archive](<https://thezerohack.com/digital-marketing>) — Laxman Muthiyah; source ID: source-2; retrieved 2026-10-02T14:43:00Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
