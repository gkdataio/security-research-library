# Shopify Exchange screenshot service crossed internal boundaries

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://shopify.engineering/one-million-dollars-in-bug-bounties>) — Peter Yaworski / Shopify · [Canonical JSON](<../../data/reports/shopify-exchange-request-isolation-2019.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Shopify Exchange's screenshot service could reach internal infrastructure that externally influenced work should not access\. Shopify confirms reported root-access capability within one infrastructure subset, explicitly excluding Shopify core; the report does not establish compromise of every container\. Shopify awarded USD 25,000 for the finding\.

**Organization:** Shopify  
**Product:** Shopify Exchange screenshot service

<a id="root-cause"></a>
## What went wrong

Server-side fetching crossed the boundary between externally influenced screenshot work and internal infrastructure\. The vendor’s remediation targeted metadata access and internal destinations; its retrospective omits authentication prerequisites and the researcher’s reasoning process\.

<a id="bounded-impact"></a>
## What the evidence shows

Shopify says the report showed root access was possible in one infrastructure subset, which did not include Shopify core\. That capability does not establish that every container was compromised or that data was taken\. Shopify disabled the screenshot service within an hour of receiving the report\. After auditing its services, it blocked access to infrastructure metadata and restricted requests to internal addresses across its infrastructure\.

## Defensive lessons

- Editorial lesson: separately enforce request-destination policy, workload privilege and infrastructure segmentation; each limits a different boundary\.
- Editorial lesson: treat metadata as privileged infrastructure data and deny unneeded service access\.
- Editorial lesson: preserve the distinction between a demonstrated access capability and a claim of widespread compromise\.

## Award and evidence

**USD 25,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: vendor\_confirmed. Shopify’s retrospective ties the amount to one report and describes its program totals in USD\. It does not establish the date of the report, award, fix or payment\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/shopify-exchange-request-isolation-2019.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2019-04-03; precision: day; basis: explicit; source: [One Million Dollars in Bug Bounties](<https://shopify.engineering/one-million-dollars-in-bug-bounties>) (source ID: primary).
- **public disclosure:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **reported:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-11T14:56:40Z. Reread Shopify’s public retrospective and checked the award, affected infrastructure boundary, mitigation timing and follow-up controls\. The underlying report was not reread; no target testing\.

- The publication date is retrospective, not the original discovery date\.
- Underlying report details were not independently reread; no additional exploit prerequisites or investigative chronology are asserted\.

## Related conceptual diagrams

- [Layer server-request destination controls](<../diagram-gallery.md#server-request-destination-policy>)

## Sources and attribution

- [One Million Dollars in Bug Bounties](<https://shopify.engineering/one-million-dollars-in-bug-bounties>) — Peter Yaworski / Shopify; source ID: primary; retrieved 2026-12-11T14:56:40Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
