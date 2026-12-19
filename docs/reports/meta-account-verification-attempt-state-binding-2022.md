# Meta account verification weakened linked SMS authentication state

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://medium.com/pentesternepal/two-factor-authentication-bypass-on-facebook-3f4ac3ea139c>) — Gtm Mänôz · [Canonical JSON](<../../data/reports/meta-account-verification-attempt-state-binding-2022.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

A weakness in phone verification let the researcher remove an SMS second factor from a linked account\. Meta confirmed the risk to SMS-based two-factor authentication and reported fixing the bug\. The demonstration did not establish access to a password or a signed-in session\. Meta’s USD 27,200 award covers one report, including the later adjustment\.

**Organization:** Meta  
**Product:** Meta Accounts Center, Instagram and Facebook SMS verification

<a id="root-cause"></a>
## What went wrong

Insufficient verification-attempt limits undermined phone ownership checks, while linked-account state changes could affect an existing SMS authentication factor\.

<a id="bounded-impact"></a>
## What the evidence shows

The vendor confirms possible SMS-based two-factor authentication bypass\. The researcher demonstrated factor revocation; this alone does not establish password disclosure or an authenticated session\.

## Defensive lessons

- Enforce verification-attempt limits consistently across linked applications\.
- Require verified ownership before changing another account’s recovery or second-factor state\.

## Award and evidence

**USD 27,200** — bug\_bounty; single\_report; status: awarded.

Evidence level: vendor\_confirmed. Vendor total for one report\. Researcher describes an initial September award and a December adjustment; component amounts are unknown and are not added on top\. USD is contextualized by earlier official program reporting; settlement is unverified\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/meta-account-verification-attempt-state-binding-2022.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2023-01-20; precision: day; basis: explicit; source: [Two Factor Authentication Bypass On Facebook](<https://medium.com/pentesternepal/two-factor-authentication-bypass-on-facebook-3f4ac3ea139c>) (source ID: researcher-writeup). Primary technical article date; distinct from the earlier vendor summary\.
- **public disclosure:** 2022-12-15; precision: day; basis: explicit; source: [Looking Back at Our Bug Bounty Program in 2022](<https://about.fb.com/news/2022/12/metas-bug-bounty-program-2022/>) (source ID: vendor-retrospective). Vendor’s high-level public summary\. Researcher confirms this same-day highlight; a 2024 update concerns another case\.
- **reported:** 2022-09-14; precision: day; basis: explicit; source: [Two Factor Authentication Bypass On Facebook](<https://medium.com/pentesternepal/two-factor-authentication-bypass-on-facebook-3f4ac3ea139c>) (source ID: researcher-writeup).
- **awarded:** 2022-12-15; precision: day; basis: explicit; source: [Two Factor Authentication Bypass On Facebook](<https://medium.com/pentesternepal/two-factor-authentication-bypass-on-facebook-3f4ac3ea139c>) (source ID: researcher-writeup). Final additional award; initial amount was awarded September 24, 2022\.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Researcher received fix confirmation October 17, 2022; exact deployment date is not established\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** 2022-12-15; precision: day; basis: explicit; source: [Looking Back at Our Bug Bounty Program in 2022](<https://about.fb.com/news/2022/12/metas-bug-bounty-program-2022/>) (source ID: vendor-retrospective).
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-19T14:17:01Z. Reread the January 2023 researcher disclosure and the December 2022 Meta retrospective\. Verified Meta’s single $27,200 total, the separate initial and additional award events, and the researcher’s October 17 fix confirmation; exact deployment and settlement remain unverified\.

- Exact reward-component amounts and cash-transfer date are unknown\.
- Fix-confirmation date does not prove an exact deployment date\.
- USD notation uses earlier official program context\.

## Sources and attribution

- [Two Factor Authentication Bypass On Facebook](<https://medium.com/pentesternepal/two-factor-authentication-bypass-on-facebook-3f4ac3ea139c>) — Gtm Mänôz; source ID: researcher-writeup; retrieved 2026-12-19T14:17:01Z.
- [Looking Back at Our Bug Bounty Program in 2022](<https://about.fb.com/news/2022/12/metas-bug-bounty-program-2022/>) — Neta Oren / Meta; source ID: vendor-retrospective; retrieved 2026-12-19T14:17:01Z.
- [Facebook Bug Bounty and BountyCon US-dollar reporting](<https://about.fb.com/ltam/news/2020/02/una-mirada-retrospectiva-a-los-aspectos-mas-destacados-de-bug-bounty-2019/>) — Dan Gurfinkel / Facebook; source ID: currency-context; retrieved 2026-10-02T18:24:00Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
