# Shopify automatic account conversion lost merchant-consent binding

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://shopify.engineering/bug-bounty-year-in-review>) — Peter Yaworski / Shopify · [Canonical JSON](<../../data/reports/shopify-collaborator-conversion-consent-2017.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Shopify's automatic conversion of ordinary accounts into collaborator accounts could grant store access without the merchant's approval\. Shopify confirms a $20,000 award and unintended access in a partner-account context\. Its retrospective does not establish the exact permissions obtained or any data extraction\.

**Organization:** Shopify  
**Product:** Shopify partner collaborator accounts

<a id="root-cause"></a>
## What went wrong

Account-conversion logic did not preserve the distinction between identity linkage and authorization to collaborate on a merchant’s store\. The vendor attributes the issue to automatic conversion of ordinary accounts into collaborator accounts\.

<a id="bounded-impact"></a>
## What the evidence shows

Shopify confirms that a partner could gain store access without merchant interaction\. It says it fixed the issue within hours by checking that the existing account was a valid store user account before converting it\. Its retrospectives do not establish the exact permissions obtained or any data extraction\.

## Defensive lessons

- Editorial lesson: require an independently verified entitlement for each role transition; matching identity attributes do not prove resource access rights\.
- Editorial lesson: preserve merchant approval when accounts are linked, merged or automatically converted\.
- Editorial lesson: model authorization before and after lifecycle transitions, including repeated or conflicting identities, using approved test accounts\.

## Award and evidence

**USD 20,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: vendor\_confirmed. One report, separate from event totals\. USD is a contextual inference from HackerOne’s 2026 platform policy, nine years after the 2017 award; that policy does not prove settlement\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/shopify-collaborator-conversion-consent-2017.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2018-02-22; precision: day; basis: explicit; source: [2017 Bug Bounty Year in Review](<https://shopify.engineering/bug-bounty-year-in-review>) (source ID: primary).
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **awarded:** 2017; precision: year; basis: explicit; source: [2017 Bug Bounty Year in Review](<https://shopify.engineering/bug-bounty-year-in-review>) (source ID: primary). The vendor identifies the award as occurring during 2017; no precise day is supplied\.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Vendor reports a fix within hours but supplies no calendar date in the reviewed retrospective\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-11T14:56:40Z. Reread both Shopify retrospectives and checked HackerOne’s current currency wording\. Shopify’s follow-up describes the account verification added in the fix\. No target testing\.

- The underlying linked HackerOne report was JavaScript-only in text retrieval and was not independently reviewed\.
- Currency context is platform-wide and later than the award; no independent payment audit is claimed\.
- No exact reporting, fix or payment date was established\.

## Sources and attribution

- [2017 Bug Bounty Year in Review](<https://shopify.engineering/bug-bounty-year-in-review>) — Peter Yaworski / Shopify; source ID: primary; retrieved 2026-12-11T14:56:40Z.
- [Vulnerability Disclosure Standards](<https://www.hackerone.com/terms/disclosure-guidelines>) — HackerOne; source ID: platform-currency; retrieved 2026-12-11T14:56:40Z.
- [One Million Dollars in Bug Bounties](<https://shopify.engineering/one-million-dollars-in-bug-bounties>) — Peter Yaworski / Shopify; source ID: vendor-follow-up; retrieved 2026-12-11T14:56:40Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
