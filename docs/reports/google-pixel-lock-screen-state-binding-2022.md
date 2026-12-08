# Pixel lock-screen completion lost security-state binding

[Report index](../reports.md) · [Diagram gallery](../diagram-gallery.md) · [Library home](../../README.md)

[Read the original source](<https://bugs.xdavidhu.me/google/2022/11/10/accidental-70k-google-pixel-lock-screen-bypass/>) — David Schütz · [Canonical JSON](<../../data/reports/google-pixel-lock-screen-state-binding-2022.json>)

<a id="what-the-evidence-establishes"></a>
## Main takeaway

Pixel lock-screen handling could accept completion of one security challenge as completion of another after the active challenge changed\. The researcher demonstrated a lock-screen bypass with physical access on Pixel 5 and 6 devices; broader Android coverage was not established\. A vendor decision published by the researcher records a USD 70,000 award for CVE-2022-20465\.

**Organization:** Google  
**Product:** Google Pixel / Android lock-screen state management

<a id="root-cause"></a>
## What went wrong

The researcher’s patch analysis attributes the issue to completion events dismissing a different active security challenge after concurrent state changes\.

<a id="bounded-impact"></a>
## What the evidence shows

Physical access could bypass the lock screen on tested Pixel 5 and 6 devices\. Broader Android coverage was not established by the researcher\.

## Defensive lessons

- Bind authentication completion to the exact challenge and security context it satisfies\.
- Model concurrent authentication-state transitions and reject stale completion events\.
- Distinguish a security patch-level label from the date an update reached devices\.

## Award and evidence

**USD 70,000** — bug\_bounty; single\_report; status: awarded.

Evidence level: researcher\_reported\_with\_vendor\_quote. Explicit USD decision for this report\. It was initially marked duplicate; the reproduced response explains an exception because the report enabled remediation\. Cash receipt is not separately documented\.

Exact source quotation and location remain in the [canonical record](<../../data/reports/google-pixel-lock-screen-state-binding-2022.json>).

## Dates

Publication window: historical / outside the preferred window; reviewed as of 2026-10-03.

- **published:** 2022-11-10; precision: day; basis: explicit; source: [Accidental $70k Google Pixel Lock Screen Bypass](<https://bugs.xdavidhu.me/google/2022/11/10/accidental-70k-google-pixel-lock-screen-bypass/>) (source ID: primary).
- **public disclosure:** 2022-11-08; precision: day; basis: explicit; source: [Google Android CNA record for CVE-2022-20465](<https://github.com/CVEProject/cvelistV5/blob/main/cves/2022/20xxx/CVE-2022-20465.json>) (source ID: vendor-cna). CVE record publication\. The Android bulletin is dated November 7; its original snapshot was not retrieved, so first appearance of this entry is not asserted\.
- **reported:** 2022-06-13; precision: day; basis: explicit; source: [Report 0016: Complete Lock Screen Bypass on Google Pixel devices](<https://feed.bugs.xdavidhu.me/bugs/0016>) (source ID: report-transcript).
- **awarded:** 2022-10-12; precision: day; basis: explicit; source: [Report 0016: Complete Lock Screen Bypass on Google Pixel devices](<https://feed.bugs.xdavidhu.me/bugs/0016>) (source ID: report-transcript).
- **fixed:** 2022-11; precision: month; basis: explicit; source: [Report 0016: Complete Lock Screen Bypass on Google Pixel devices](<https://feed.bugs.xdavidhu.me/bugs/0016>) (source ID: report-transcript). The researcher confirmed the fix in the November 2022 Pixel update \(patch level 2022-11-05\)\. The Android bulletin lists this CVE under its 2022-11-01 patch level\. Neither label is an exact device rollout date\.
- **paid:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **award announced:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.
- **mitigated:** Unknown; precision: unknown; basis: not\_reported; source: Not recorded.

## Verification limits

Reviewed: 2026-12-08T14:36:56Z. Rechecked the researcher article and reproduced award decision, the Google-authored CVE record, and both Android and Pixel bulletins\. Distinguished the Android patch level that lists this CVE from the Pixel update’s patch level and from rollout dates\.

- The award decision is reproduced by the researcher, not independently published by the vendor\.
- Payment completion is unverified\.
- Vendor patch-level labels and bulletin publication dates do not establish each device’s update deployment date\.

## Sources and attribution

- [Accidental $70k Google Pixel Lock Screen Bypass](<https://bugs.xdavidhu.me/google/2022/11/10/accidental-70k-google-pixel-lock-screen-bypass/>) — David Schütz; source ID: primary; retrieved 2026-12-08T14:36:56Z.
- [Report 0016: Complete Lock Screen Bypass on Google Pixel devices](<https://feed.bugs.xdavidhu.me/bugs/0016>) — David Schütz; source ID: report-transcript; retrieved 2026-12-08T14:36:56Z.
- [Android Security Bulletin, November 2022](<https://source.android.com/docs/security/bulletin/2022-11-01>) — Android Open Source Project / Google; source ID: android-bulletin; retrieved 2026-12-08T14:36:56Z.
- [Pixel Update Bulletin, November 2022](<https://source.android.com/docs/security/bulletin/pixel/2022-11-01>) — Google; source ID: pixel-bulletin; retrieved 2026-12-08T14:36:56Z.
- [Google Android CNA record for CVE-2022-20465](<https://github.com/CVEProject/cvelistV5/blob/main/cves/2022/20xxx/CVE-2022-20465.json>) — Google Android CNA, distributed through the CVE Program; source ID: vendor-cna; retrieved 2026-12-08T14:36:56Z.

Original summary: Security Research Library contributors, CC BY 4.0. Linked sources retain their own rights. [License scope](../../LICENSE.md).
