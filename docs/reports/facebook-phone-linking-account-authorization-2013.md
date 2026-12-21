# Facebook phone linking lacked account-specific authorization

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://whitton.io/articles/hijacking-a-facebook-account-with-sms/>) — Jack Whitton · [Canonical JSON](<../../data/reports/facebook-phone-linking-account-authorization-2013.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Facebook checked possession of a phone without separately checking permission to add it to the selected account for recovery\. The 2013 researcher disclosure reports a $20,000 award\. The lesson still applies: controlling a recovery phone does not prove ownership of the account it will recover\.

**Organization:** Meta \(Facebook\)  
**Product:** Facebook phone linking and account recovery

<a id="root-cause"></a>
## What went wrong

Phone possession and requester reauthentication did not establish permission to change the selected account\. The missing boundary was authorization over the account receiving a recovery factor\.

<a id="bounded-impact"></a>
## What the evidence shows

The researcher reports completing account recovery and changing the password without victim interaction, with a researcher-controlled account and phone\. The broader claim of access to any account is not independently verified\.

## Defensive lessons

- Bind recovery-factor enrollment to the authenticated subject and authorized account\.
- Possession of a new factor cannot substitute for authority over the account it will recover\.

## Award and evidence

**USD 20,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported. The researcher states an assigned award, not a settlement\. USD is a contextual inference from Facebook’s later official US-dollar program reporting in February 2020, nearly seven years after this disclosure; that source does not independently establish this award’s denomination or payment\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/facebook-phone-linking-account-authorization-2013.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2013-06-26; precision: day; basis: explicit; source: [Hijacking a Facebook Account with SMS](<https://whitton.io/articles/hijacking-a-facebook-account-with-sms/>) (source ID: researcher-writeup).
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** 2013-05-23; precision: day; basis: explicit; source: [Hijacking a Facebook Account with SMS](<https://whitton.io/articles/hijacking-a-facebook-account-with-sms/>) (source ID: researcher-writeup).
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** 2013-05-28; precision: day; basis: explicit; source: [Hijacking a Facebook Account with SMS](<https://whitton.io/articles/hijacking-a-facebook-account-with-sms/>) (source ID: researcher-writeup). Researcher timeline records both acknowledgment and fix on May 28, 2013; independent deployment timing is unverified\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-21T14:18:46Z. Rechecked the dated researcher disclosure, report and fix timeline, individual award statement and later official Facebook USD context\. No live testing or independent settlement evidence\.

- Exact award and payment dates are unknown; assigned does not establish paid\.
- Currency is inferred from later official program context, not explicit in the individual award statement\.
- Researcher reports the fix added account-specific permission validation; implementation and discovery history are not supplied\.
- The source reports a completed password change but provides no independent evidence of population-wide impact or exploitation in the wild\.

## Sources and attribution

- [Hijacking a Facebook Account with SMS](<https://whitton.io/articles/hijacking-a-facebook-account-with-sms/>) — Jack Whitton; source ID: researcher-writeup; retrieved 2026-12-21T14:18:46Z.
- [Facebook 2019 Bug Bounty retrospective, official Spanish edition](<https://about.fb.com/ltam/news/2020/02/una-mirada-retrospectiva-a-los-aspectos-mas-destacados-de-bug-bounty-2019/>) — Dan Gurfinkel / Facebook; source ID: currency-context; retrieved 2026-12-21T14:18:46Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
