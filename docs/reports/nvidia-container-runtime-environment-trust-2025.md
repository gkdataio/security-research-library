# NVIDIA container initialization inherited untrusted execution context

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://www.wiz.io/blog/nvidia-ai-vulnerability-cve-2025-23266-nvidiascape>) — Nir Ohfeld and Shir Tamari / Wiz Research · [Canonical JSON](<../../data/reports/nvidia-container-runtime-environment-trust-2025.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

NVIDIA Container Toolkit let container-controlled settings influence privileged startup work on the host\. An untrusted image could consequently lead to code execution with elevated host permissions, depending on runtime configuration; NVIDIA explicitly excludes systems using crun from this CVE\. ZDI awarded Wiz researchers USD 30,000 for this single Pwn2Own Berlin 2025 entry\.

**Organization:** NVIDIA  
**Product:** NVIDIA Container Toolkit

<a id="root-cause"></a>
## What went wrong

A container-startup helper ran with host privileges but inherited environment variables supplied by the container image\. Workload-controlled settings could therefore affect execution inside a privileged host process\.

<a id="bounded-impact"></a>
## What the evidence shows

An untrusted container image could lead to code execution with elevated host permissions\. Scope depends on runtime configuration; NVIDIA explicitly excludes systems using crun from this CVE\.

## Defensive lessons

- Keep privileged runtime initialization independent of workload-controlled configuration\.
- NVIDIA lists Container Toolkit 1\.17\.8 and GPU Operator 25\.3\.2 as updates in its bulletin\. Kubernetes Device Plugin and MIG Manager have separate version and configuration requirements; follow the bulletin for the components you run\.

## Award and evidence

**USD 30,000** — competition\_award; single\_competition\_entry; status: awarded.

Evidence level: organizer\_confirmed. One competition-entry award, not the researchers’ event total\. Official rules specify US currency; recipient allocation and actual cash settlement are unverified\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/nvidia-container-runtime-environment-trust-2025.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2025-07-17; precision: day; basis: explicit; source: [NVIDIAScape: NVIDIA Container Toolkit CVE-2025-23266](<https://www.wiz.io/blog/nvidia-ai-vulnerability-cve-2025-23266-nvidiascape>) (source ID: researcher-report). Primary research article publication; earlier competition results are separately dated\.
- **public disclosure:** 2025-05-17; precision: day; basis: explicit; source: [Pwn2Own Berlin 2025 daily results](<https://www.zerodayinitiative.com/blog/2025/5/17/pwn2own-berlin-2025-day-three-results>) (source ID: competition-results). Public demonstration and result; vendor technical advisory followed later\.
- **reported:** 2025-05-17; precision: day; basis: explicit; source: [NVIDIAScape: NVIDIA Container Toolkit CVE-2025-23266](<https://www.wiz.io/blog/nvidia-ai-vulnerability-cve-2025-23266-nvidiascape>) (source ID: researcher-report). The researchers explicitly date this CVE’s initial vendor report at Pwn2Own to May 17\. ZDI separately lists June 5 as its vendor-notification date; that later coordination event is not substituted for the initial report\.
- **awarded:** 2025-05-17; precision: day; basis: explicit; source: [Pwn2Own Berlin 2025 daily results](<https://www.zerodayinitiative.com/blog/2025/5/17/pwn2own-berlin-2025-day-three-results>) (source ID: competition-results). Award announced for the named individual entry\.
- **fixed:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded. Vendor bulletin initially released July 15, 2025 and later revised affected products and fixes; the exact release date for each patched component was not established\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** 2025-05-17; precision: day; basis: explicit; source: [Pwn2Own Berlin 2025 daily results](<https://www.zerodayinitiative.com/blog/2025/5/17/pwn2own-berlin-2025-day-three-results>) (source ID: competition-results).
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-06T14:57:36Z. Rechecked the researcher’s demonstration and disclosure dates, the organizer’s USD 30,000 entry and rules, and NVIDIA’s revised product-specific remediation table\.

- Historical technical publication, outside the preferred twelve-month window\.
- One awarded competition entry shared by two named researchers; recipient splits and cash-transfer date are unknown\.
- NVIDIA credits an additional finder, without assigning that person this competition award\.
- Vendor bulletin was updated after initial disclosure; affected configurations and product-specific fixed releases should be read there\.

## Sources and attribution

- [NVIDIAScape: NVIDIA Container Toolkit CVE-2025-23266](<https://www.wiz.io/blog/nvidia-ai-vulnerability-cve-2025-23266-nvidiascape>) — Nir Ohfeld and Shir Tamari / Wiz Research; source ID: researcher-report; retrieved 2026-10-02T17:39:00Z.
- [Pwn2Own Berlin 2025 daily results](<https://www.zerodayinitiative.com/blog/2025/5/17/pwn2own-berlin-2025-day-three-results>) — Dustin Childs / Zero Day Initiative; source ID: competition-results; retrieved 2026-10-02T17:39:00Z.
- [Pwn2Own Berlin 2025 rules](<https://www.zerodayinitiative.com/Pwn2OwnBerlin2025Rules.html>) — Trend Micro Zero Day Initiative; source ID: competition-rules; retrieved 2026-10-02T17:39:00Z.
- [NVIDIA Container Toolkit security bulletin, July 2025](<https://nvidia.custhelp.com/app/answers/detail/a_id/5659>) — NVIDIA PSIRT; source ID: vendor-advisory; retrieved 2026-12-06T14:57:36Z.
- [ZDI-25-626 NVIDIA Container Toolkit advisory](<https://www.zerodayinitiative.com/advisories/ZDI-25-626/>) — Zero Day Initiative; source ID: zdi-advisory; retrieved 2026-10-02T17:39:00Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
