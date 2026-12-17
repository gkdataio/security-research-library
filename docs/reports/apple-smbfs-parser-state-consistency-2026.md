# macOS SMBFS error handling left inconsistent kernel parser state

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://github.com/petermalone/CVE-2026-84543>) — Peter Malone · [Canonical JSON](<../../data/reports/apple-smbfs-parser-state-consistency-2026.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Rejecting a network response did not fully reset macOS filesystem state\. The researcher demonstrated kernel crashes when a Mac connected to a malicious SMB share, but did not demonstrate general-purpose code execution\. He reports a $20,000 award and subsequent payment\.

**Organization:** Apple  
**Product:** macOS SMB filesystem

<a id="root-cause"></a>
## What went wrong

A rejected network response left related fields out of sync\. Later filesystem code treated the incomplete state as valid\.

<a id="bounded-impact"></a>
## What the evidence shows

The Mac had to connect to a malicious SMB share; the researcher reproduced kernel panics on Apple silicon with guest access on macOS Tahoe 26\.4 and 26\.5 beta 4\. Apple also lists possible kernel-memory corruption\. The report does not establish general-purpose code execution\.

## Defensive lessons

- Publish related parser fields atomically only after validation succeeds; reset them consistently on every failure\.
- Require consumers to validate compound state, not merely individual fields\.
- Apple reports improved bounds checking; the researcher's temporary-state design is a recommendation, not a verified patch description\.

## Award and evidence

**USD 20,000** — bug\_bounty; single\_vulnerability; status: paid.

Evidence level: researcher\_reported. One CVE-specific award, not the researcher's cumulative earnings\. Source uses $; Apple's official bounty announcement supplies US-dollar program context only\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/apple-smbfs-parser-state-consistency-2026.json>).

## Dates

Publication window: uncertain original publication date; reviewed as of 2026-10-03.

- **published:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Original detailed README publication date was not established; advisory release is not substituted\.
- **public disclosure:** 2026-09-14; precision: day; basis: explicit; source: [About the security content of macOS Golden Gate 27](<https://support.apple.com/en-us/149035>) (source ID: vendor). Vendor security advisory; the researcher README publication date is not established\.
- **reported:** 2026-05-03; precision: day; basis: explicit; source: [CVE-2026-84543: a remote kernel vulnerability in macOS SMBFS](<https://github.com/petermalone/CVE-2026-84543>) (source ID: primary).
- **awarded:** 2026-05-14; precision: day; basis: explicit; source: [CVE-2026-84543: a remote kernel vulnerability in macOS SMBFS](<https://github.com/petermalone/CVE-2026-84543>) (source ID: primary).
- **fixed:** 2026-09-14; precision: day; basis: explicit; source: [About the security content of macOS Golden Gate 27](<https://support.apple.com/en-us/149035>) (source ID: vendor). Golden Gate 27 release and matching SMB advisory\.
- **paid:** 2026-06-15; precision: day; basis: explicit; source: [CVE-2026-84543: a remote kernel vulnerability in macOS SMBFS](<https://github.com/petermalone/CVE-2026-84543>) (source ID: primary).
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-17T14:48:44Z. Reread Malone’s public timeline for the separately dated $20,000 award notification and researcher-reported receipt\. Matched CVE-2026-84543 to Apple’s Golden Gate 27 SMB entry, which confirms improved bounds checking without describing the implementation\. Apple’s 2022 announcement gives program-level currency context only\.

- Payment is researcher-reported, not independently audited\.
- Detailed disclosure publication date remains unknown\.
- Researcher did not independently verify the production patch\.
- USD denomination is inferred from Apple’s 2022 program announcement; the researcher states only $, and no contemporaneous currency-specific payment evidence was reviewed\.

## Sources and attribution

- [CVE-2026-84543: a remote kernel vulnerability in macOS SMBFS](<https://github.com/petermalone/CVE-2026-84543>) — Peter Malone; source ID: primary; retrieved 2026-12-17T14:48:44Z.
- [About the security content of macOS Golden Gate 27](<https://support.apple.com/en-us/149035>) — Apple; source ID: vendor; retrieved 2026-12-17T14:48:44Z.
- [Apple expands industry-leading commitment to protect users from highly targeted mercenary spyware](<https://www.apple.com/nz/newsroom/2022/07/apple-expands-commitment-to-protect-users-from-mercenary-spyware/>) — Apple; source ID: currency-context; retrieved 2026-12-17T14:48:44Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
