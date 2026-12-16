# Meta Quest login migration lost OAuth credential confinement

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://ysamm.com/uncategorized/2023/01/29/account-takeover-of-facebook-oculus-accounts-due-to-first-party-access_token-stealing.html>) — Youssef Sammouda · [Canonical JSON](<../../data/reports/meta-quest-oauth-redirect-confidentiality-2022.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

A flaw in Meta Quest’s sign-in flow could expose access tokens to the wrong recipient\. Meta says taking over an account would have required user interaction and that its investigation found no evidence of abuse\. Meta confirmed a fix by December 15, 2022, and a USD 44,250 award including bonuses\. The researcher’s later writeup did not establish that every related redirect issue was fixed\.

**Organization:** Meta  
**Product:** Meta Quest / Oculus account login

<a id="root-cause"></a>
## What went wrong

During an identity-system migration, a previously permitted OAuth return destination began forwarding credentials through a changed redirect flow\. The researcher compared behavior before and after the change and found that an earlier credential-containment control had been lost\. Trusting the first destination did not establish that the eventual recipient was allowed to receive the credential\.

<a id="bounded-impact"></a>
## What the evidence shows

The researcher reports exposure of a privileged first-party credential with account-access implications\. Meta confirms possible account takeover requiring user interaction and says its investigation found no abuse\. Those statements do not establish that customer accounts were actually compromised\.

## Defensive lessons

- Reassess credential handling and destination trust whenever an identity provider or login flow changes\.
- Preserve authorization checks through the full return flow; an initially permitted destination is not a guarantee about later recipients\.
- Treat recommendations here as defensive design principles, not a reconstruction of the vendor’s undisclosed patch\.

## Award and evidence

**USD 44,250** — bug\_bounty; single\_report; status: awarded.

Evidence level: vendor\_confirmed. Vendor-confirmed total attached to one report\. Researcher identifies BountyCon and Highest Impact Report bonuses but gives no component allocation; they are not added again\. USD uses earlier official program context\. Award confirmation does not establish cash settlement\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/meta-quest-oauth-redirect-confidentiality-2022.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2023-01-29; precision: day; basis: explicit; source: [Account takeover of Facebook/Oculus accounts due to First-Party access\_token stealing](<https://ysamm.com/uncategorized/2023/01/29/account-takeover-of-facebook-oculus-accounts-due-to-first-party-access_token-stealing.html>) (source ID: researcher-writeup). Article date also appears in the researcher’s archive index; historical publication, not the archive’s separate January 2026 entries\.
- **public disclosure:** 2022-12-15; precision: day; basis: explicit; source: [Looking Back at Our Bug Bounty Program in 2022](<https://about.fb.com/news/2022/12/metas-bug-bounty-program-2022/>) (source ID: vendor-retrospective). Dated vendor summary precedes the technical article\. The page’s December 2024 update explicitly concerns another report\.
- **reported:** 2022-08-27; precision: day; basis: explicit; source: [Account takeover of Facebook/Oculus accounts due to First-Party access\_token stealing](<https://ysamm.com/uncategorized/2023/01/29/account-takeover-of-facebook-oculus-accounts-due-to-first-party-access_token-stealing.html>) (source ID: researcher-writeup).
- **awarded:** 2022-09-25; precision: day; basis: explicit; source: [Account takeover of Facebook/Oculus accounts due to First-Party access\_token stealing](<https://ysamm.com/uncategorized/2023/01/29/account-takeover-of-facebook-oculus-accounts-due-to-first-party-access_token-stealing.html>) (source ID: researcher-writeup). Researcher’s dated total including bonuses; exact funds-transfer date is not established\.
- **fixed:** 2022-09-25; precision: day; basis: explicit; source: [Account takeover of Facebook/Oculus accounts due to First-Party access\_token stealing](<https://ysamm.com/uncategorized/2023/01/29/account-takeover-of-facebook-oculus-accounts-due-to-first-party-access_token-stealing.html>) (source ID: researcher-writeup). Researcher labels this as the Meta fix date\. The article withholds details of a separate redirect component that it says was not fully fixed; this is not a claim that every component was remediated that day\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** 2022-12-15; precision: day; basis: explicit; source: [Looking Back at Our Bug Bounty Program in 2022](<https://about.fb.com/news/2022/12/metas-bug-bounty-program-2022/>) (source ID: vendor-retrospective).
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-16T14:45:22Z. Rechecked Meta’s dated announcement against the researcher timeline\. Both confirm the same total award\. The researcher dates the fix to September 25, 2022; Meta confirms it by its December announcement without giving a deployment date or confirming a transfer\.

- Bonus components are not individually quantified; the documented total is counted once\.
- The technical article says an associated redirect detail was withheld because it was not fully fixed at publication\. No current vulnerability or exact patch implementation is inferred\.
- The vendor reports no evidence of abuse; this is not proof that abuse was impossible\.
- Cash settlement is unverified; USD denomination uses earlier official program context\.

## Sources and attribution

- [Account takeover of Facebook/Oculus accounts due to First-Party access\_token stealing](<https://ysamm.com/uncategorized/2023/01/29/account-takeover-of-facebook-oculus-accounts-due-to-first-party-access_token-stealing.html>) — Youssef Sammouda; source ID: researcher-writeup; retrieved 2026-12-16T14:45:22Z.
- [Looking Back at Our Bug Bounty Program in 2022](<https://about.fb.com/news/2022/12/metas-bug-bounty-program-2022/>) — Neta Oren / Meta; source ID: vendor-retrospective; retrieved 2026-12-16T14:45:22Z.
- [Facebook Bug Bounty and BountyCon US-dollar reporting](<https://about.fb.com/ltam/news/2020/02/una-mirada-retrospectiva-a-los-aspectos-mas-destacados-de-bug-bounty-2019/>) — Dan Gurfinkel / Facebook; source ID: currency-context; retrieved 2026-10-02T18:24:00Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
