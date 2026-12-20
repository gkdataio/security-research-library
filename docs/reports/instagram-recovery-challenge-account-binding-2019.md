# Instagram recovery challenges were insufficiently bound to accounts

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://thezerohack.com/hack-instagram-again>) — Laxman Muthiyah · [Canonical JSON](<../../data/reports/instagram-recovery-challenge-account-binding-2019.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Instagram did not consistently keep account recovery tied to the account and its associated verification state\. Muthiyah describes a separate, less severe account-takeover finding than his earlier report, says it was fixed, and reports a $10,000 reward\. Facebook’s retrospective of its 2019 program provides contextual USD evidence, not confirmation of this individual payment\.

**Organization:** Facebook / Instagram  
**Product:** Instagram account recovery

<a id="root-cause"></a>
## What went wrong

Recovery challenge state did not maintain sufficiently strict binding among account, device context, and verification secret\. Review challenge ownership and uniqueness throughout the recovery lifecycle\.

<a id="bounded-impact"></a>
## What the evidence shows

Researcher reports a separate, lower-severity account-takeover finding, fixed before publication\.

## Defensive lessons

- Editorial lesson: bind each recovery challenge to its intended account; a shared device context is not evidence of account ownership\.
- Editorial review objective: use synthetic-account unit tests to verify that sharing a device context cannot make one account's recovery challenge authorize another account's recovery\.

## Award and evidence

**USD 10,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. Individual finding, distinct from the researcher’s other Instagram recovery report; no additional bonus is counted\. The primary article states $10000 without naming the currency\. USD is a contextual inference from source-3, Facebook’s official 2019 program retrospective published February 7, 2020, roughly six months after the August 25, 2019 original article publication\. The retrospective reports program-wide amounts in USD; it does not independently establish the denomination or settlement of this individual award\. Exact award/payment dates remain unknown\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/instagram-recovery-challenge-account-binding-2019.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2019-08-25; precision: day; basis: explicit; source: [Original publication archive](<https://thezerohack.com/digital-marketing>) (source ID: source-2). Original publication date preserved by the author’s archive; current article header is a later update\.
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-20T14:43:15Z. Reread Muthiyah’s article and original publication archive\. The author describes a separate, less severe recovery issue with a $10,000 reward and a fix before the article, but no exact report, award or fix date\. The archive dates publication August 25, 2019; the current article header shows December 6, 2024\. Facebook’s later program retrospective supplies USD context only\.

- The current 2024 article header is not the original disclosure date
- Exact report, fix, and award dates are unavailable
- No independent vendor-hosted payout confirmation retrieved
- Current article update: 2024-12-06; original publication is stored separately\.
- USD is inferred from later program-wide context \(source-3\), not explicitly stated by the individual award source; neither individual denomination nor cash settlement is independently confirmed\.

## Related conceptual diagrams

- [Recovery must preserve account ownership](<../diagram-gallery.md#account-recovery-challenge-lifecycle>)

## Sources and attribution

- [Instagram recovery challenges were insufficiently bound to accounts](<https://thezerohack.com/hack-instagram-again>) — Laxman Muthiyah; source ID: primary; retrieved 2026-12-20T14:43:15Z.
- [Original publication archive](<https://thezerohack.com/digital-marketing>) — Laxman Muthiyah; source ID: source-2; retrieved 2026-12-20T14:43:15Z.
- [Facebook 2019 Bug Bounty retrospective — contextual USD denomination only](<https://about.fb.com/ltam/news/2020/02/una-mirada-retrospectiva-a-los-aspectos-mas-destacados-de-bug-bounty-2019/>) — Dan Gurfinkel / Facebook; source ID: source-3; retrieved 2026-12-20T14:43:15Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
