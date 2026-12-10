# Facebook error responses exposed unintended application data

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://about.fb.com/ltam/news/2020/02/una-mirada-retrospectiva-a-los-aspectos-mas-destacados-de-bug-bounty-2019/>) — Dan Gurfinkel / Facebook · [Canonical JSON](<../../data/reports/facebook-error-response-data-isolation-2019.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Facebook error responses could include application data that the requester should not receive\. The initial finding led Facebook to review a broader error-handling problem\. Facebook confirms a USD 65,000 payment for the report\.

**Organization:** Meta \(Facebook\)  
**Product:** Facebook copyright-management endpoint and shared error handling

<a id="root-cause"></a>
## What went wrong

An error-handling configuration could include unintended application data in a response; subsequent review found a broader framework issue\.

<a id="bounded-impact"></a>
## What the evidence shows

Facebook said a copyright-management error response could have returned unintended data fragments\. The vendor assessed broader potential impact when setting the award, but did not document a wider disclosure\.

## Defensive lessons

- Apply data-minimization rules to error responses as well as successful responses\.
- After fixing a single response, check whether the same error-handling framework could expose data elsewhere\. Facebook reported an initial fix within hours and a broader framework fix after that review\.

## Award and evidence

**USD 65,000** — bug\_bounty; single\_report; status: paid.

Evidence level: vendor\_confirmed. Vendor explicitly identifies USD and says the report was paid\. Exact transfer date is unknown; this is not the event or program total\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/facebook-error-response-data-isolation-2019.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2020-02-07; precision: day; basis: explicit; source: [2019 Bug Bounty highlights, official Spanish edition](<https://about.fb.com/ltam/news/2020/02/una-mirada-retrospectiva-a-los-aspectos-mas-destacados-de-bug-bounty-2019/>) (source ID: vendor-retrospective). Initial page date; a separate May 7, 2020 update is displayed\.
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. The reviewed vendor retrospective was published February 7, 2020; earliest public disclosure is not established\.
- **reported:** 2019-09; precision: month; basis: inferred; source: [2019 Bug Bounty highlights, official Spanish edition](<https://about.fb.com/ltam/news/2020/02/una-mirada-retrospectiva-a-los-aspectos-mas-destacados-de-bug-bounty-2019/>) (source ID: vendor-retrospective). September event in the vendor’s 2019 retrospective; the day is unspecified\.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Vendor states an initial fix followed within hours of the report, then broader framework remediation; exact deployment dates are not supplied\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Vendor confirms payment but gives no transfer date\.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-10T14:18:52Z. Re-read Facebook’s official Spanish-language retrospective\. Checked the USD 65,000 payment, the scope of the reported finding, and the initial and follow-up remediation\. No target testing performed\.

- Historical case; exact award, settlement and deployment dates are unknown\.
- The source gives a high-level finding, not a complete technical advisory\.

## Related conceptual diagrams

- [Failures need separate public and diagnostic contracts](<../diagram-gallery.md#error-diagnostic-disclosure-boundary>)

## Sources and attribution

- [2019 Bug Bounty highlights, official Spanish edition](<https://about.fb.com/ltam/news/2020/02/una-mirada-retrospectiva-a-los-aspectos-mas-destacados-de-bug-bounty-2019/>) — Dan Gurfinkel / Facebook; source ID: vendor-retrospective; retrieved 2026-12-10T14:18:52Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
