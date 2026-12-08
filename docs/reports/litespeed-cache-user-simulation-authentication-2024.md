# LiteSpeed Cache privileged user simulation relied on weak security tokens

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://patchstack.com/articles/critical-privilege-escalation-in-litespeed-cache-plugin-affecting-5-million-sites/>) — Rafie Muhammad / Patchstack · [Canonical JSON](<../../data/reports/litespeed-cache-user-simulation-authentication-2024.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

LiteSpeed Cache relied on a predictable, reusable token for privileged user simulation, allowing unauthenticated users to gain administrator privileges on affected installations\. The advisory identifies an operating-system limitation, so installation totals should not be treated as affected-site counts\. Patchstack confirmed a USD 14,400 Zero Day award\.

**Organization:** LiteSpeed Technologies  
**Product:** LiteSpeed Cache WordPress plugin

<a id="root-cause"></a>
## What went wrong

Privileged user simulation relied on a predictable, reusable token without adequate context binding\.

<a id="bounded-impact"></a>
## What the evidence shows

Unauthenticated users could obtain administrator privileges on affected installations\. The advisory identifies an operating-system limitation, so plugin installation totals do not establish affected-site counts\.

## Defensive lessons

- Use cryptographically secure token generation, explicit authorization, context binding and limited lifetimes\.
- Treat impersonation and user-simulation features as privileged authentication boundaries\.
- Update affected installations to a current supported release\. Version 6\.4 was the first release with this fix\.

## Award and evidence

**USD 14,400** — bug\_bounty; single\_vulnerability; status: awarded.

Evidence level: platform\_confirmed. The original advisory names a USD 14,400 Zero Day award\. Patchstack later reports $16,400 paid for the same finding\. Do not add the two figures; the sources do not break down the difference or give an exact payment date\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/litespeed-cache-user-simulation-authentication-2024.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2024-08-21; precision: day; basis: explicit; source: [LiteSpeed Cache CVE-2024-28000 coordinated advisory](<https://patchstack.com/articles/critical-privilege-escalation-in-litespeed-cache-plugin-affecting-5-million-sites/>) (source ID: platform-advisory).
- **public disclosure:** 2024-08-19; precision: day; basis: explicit; source: [LiteSpeed Cache CVE-2024-28000 coordinated advisory](<https://patchstack.com/articles/critical-privilege-escalation-in-litespeed-cache-plugin-affecting-5-million-sites/>) (source ID: platform-advisory). Initial platform vulnerability-database publication preceded the full advisory\.
- **reported:** 2024-08-01; precision: day; basis: explicit; source: [LiteSpeed Cache CVE-2024-28000 coordinated advisory](<https://patchstack.com/articles/critical-privilege-escalation-in-litespeed-cache-plugin-affecting-5-million-sites/>) (source ID: platform-advisory). Report received by Patchstack; vendor contacted August 5\.
- **awarded:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **fixed:** 2024-08-13; precision: day; basis: explicit; source: [LiteSpeed Cache CVE-2024-28000 coordinated advisory](<https://patchstack.com/articles/critical-privilege-escalation-in-litespeed-cache-plugin-affecting-5-million-sites/>) (source ID: platform-advisory). Version 6\.4 shipped the fix to the WordPress plugin directory on August 13\. This is the first patched version for this CVE, not a recommendation to install that historical version today\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Payment acknowledged in September 6, 2024 interview, without a settlement date\.
- **award announced:** 2024-08-21; precision: day; basis: explicit; source: [LiteSpeed Cache CVE-2024-28000 coordinated advisory](<https://patchstack.com/articles/critical-privilege-escalation-in-litespeed-cache-plugin-affecting-5-million-sites/>) (source ID: platform-advisory). Direct award amount stated in the advisory; earliest announcement not independently established\.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-08T14:36:56Z. Rechecked Patchstack’s coordinated advisory, researcher interview and annual retrospective\. LiteSpeed independently confirmed the first patched release; the two published bounty figures describe different scopes, not two payouts\.

- Exact award and payment dates are absent\. The recorded component is not the later reported total\.
- The advisory describes Windows-specific limitations\.
- The disclosed patch added token checks and lifetime controls; the researcher’s recommended random-generator improvement was deferred for compatibility\.

## Sources and attribution

- [LiteSpeed Cache CVE-2024-28000 coordinated advisory](<https://patchstack.com/articles/critical-privilege-escalation-in-litespeed-cache-plugin-affecting-5-million-sites/>) — Rafie Muhammad / Patchstack; source ID: platform-advisory; retrieved 2026-12-08T14:36:56Z.
- [Interview with John Blackbourn](<https://patchstack.com/articles/interview-with-john-blackbourn/>) — Maciek Palmowski / Patchstack; source ID: platform-interview; retrieved 2026-12-08T14:36:56Z.
- [State of WordPress Security 2025](<https://patchstack.com/whitepaper/state-of-wordpress-security-in-2025/>) — Patchstack; source ID: platform-retrospective; retrieved 2026-12-08T14:36:56Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
