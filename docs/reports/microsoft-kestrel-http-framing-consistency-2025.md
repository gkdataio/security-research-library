# Kestrel HTTP framing differed across proxy and application boundaries

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://www.praetorian.com/blog/how-i-found-the-worst-asp-net-vulnerability-a-10k-bug-cve-2025-55315/>) — Siddhant Kalgutkar / Praetorian · [Canonical JSON](<../../data/reports/microsoft-kestrel-http-framing-consistency-2025.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Kestrel and an upstream proxy could disagree about where one HTTP request ended and another began\. This could bypass security checks in affected deployments, but the consequences depended on the full proxy and application setup\. The researcher reports a USD 10,000 award\.

**Organization:** Microsoft  
**Product:** ASP\.NET Core / Kestrel

<a id="root-cause"></a>
## What went wrong

Kestrel accepted malformed HTTP/1\.1 chunk metadata that an upstream proxy could interpret differently\. The two parsers could then disagree about where one request ended and the next began\.

<a id="bounded-impact"></a>
## What the evidence shows

Security controls could be bypassed in affected deployments\. Consequences depended on the complete proxy/application architecture, not merely the presence of Kestrel\.

## Defensive lessons

- Define consistent message-boundary contracts across intermediaries and application servers; reject ambiguous framing\.
- Microsoft listed ASP\.NET Core 8\.0\.21, 9\.0\.10, and 10\.0\.0-rc\.2\.25502\.107 as the first patched releases on their respective tracks\. Use a current supported patched runtime, and rebuild and redeploy self-contained applications with that runtime\.

## Award and evidence

**USD 10,000** — bug\_bounty; single\_vulnerability; status: awarded.

Evidence level: researcher\_reported. Exact award comes from the researcher\. The July 31, 2025 official program announcement supplies USD context only; its later award-table changes do not establish this amount\. Payment completion is unverified\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/microsoft-kestrel-http-framing-consistency-2025.json>).

## Dates

Publication window: within the preferred 12-month window; reviewed as of 2026-10-03.

- **published:** 2025-11-07; precision: day; basis: explicit; source: [ASP\.NET Core CVE-2025-55315 disclosure and award timeline](<https://www.praetorian.com/blog/how-i-found-the-worst-asp-net-vulnerability-a-10k-bug-cve-2025-55315/>) (source ID: researcher-writeup). Detailed article date; vendor disclosure preceded it\.
- **public disclosure:** 2025-10-14; precision: day; basis: explicit; source: [Microsoft Security Advisory CVE-2025-55315](<https://github.com/dotnet/aspnetcore/security/advisories/GHSA-5rrx-jjjq-q2r5>) (source ID: vendor-advisory).
- **reported:** 2025-06-22; precision: day; basis: explicit; source: [ASP\.NET Core CVE-2025-55315 disclosure and award timeline](<https://www.praetorian.com/blog/how-i-found-the-worst-asp-net-vulnerability-a-10k-bug-cve-2025-55315/>) (source ID: researcher-writeup).
- **awarded:** 2025-07-21; precision: day; basis: explicit; source: [ASP\.NET Core CVE-2025-55315 disclosure and award timeline](<https://www.praetorian.com/blog/how-i-found-the-worst-asp-net-vulnerability-a-10k-bug-cve-2025-55315/>) (source ID: researcher-writeup).
- **fixed:** 2025-10-14; precision: day; basis: explicit; source: [ASP\.NET Core CVE-2025-55315 disclosure and award timeline](<https://www.praetorian.com/blog/how-i-found-the-worst-asp-net-vulnerability-a-10k-bug-cve-2025-55315/>) (source ID: researcher-writeup). Public patch release; vendor advisory independently identifies patched versions\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. First public award-announcement date is not established\.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-05T14:41:16Z. Rechecked the researcher’s dated award and disclosure timeline, Microsoft’s October 14 advisory and patched versions, and the official USD program context\.

- The award and its date are researcher-reported, not independently vendor-confirmed\.
- Impact varies with deployment architecture; generic consequences are not evidence of actual victim compromise\.
- Dollar notation is interpreted through official program currency context; no conversion is used\.

## Sources and attribution

- [ASP\.NET Core CVE-2025-55315 disclosure and award timeline](<https://www.praetorian.com/blog/how-i-found-the-worst-asp-net-vulnerability-a-10k-bug-cve-2025-55315/>) — Siddhant Kalgutkar / Praetorian; source ID: researcher-writeup; retrieved 2026-10-02T16:20:00Z.
- [Microsoft Security Advisory CVE-2025-55315](<https://github.com/dotnet/aspnetcore/security/advisories/GHSA-5rrx-jjjq-q2r5>) — Microsoft \.NET security team; source ID: vendor-advisory; retrieved 2026-12-05T14:41:16Z.
- [\.NET Bounty Program update, July 31, 2025](<https://www.microsoft.com/en-us/msrc/blog/2025/07/net-bounty-program-now-offers-up-to-40000-in-awards>) — Madeline Eckert and Barry Dorrans / Microsoft; source ID: currency-context; retrieved 2026-10-02T16:21:00Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
