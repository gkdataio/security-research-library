# Public program activity feed

[Raw activity JSON](https://raw.githubusercontent.com/gkdataio/security-research-library/main/exports/program-activity.json) · [Raw Bugcrowd program catalog](https://raw.githubusercontent.com/gkdataio/security-research-library/main/exports/bugcrowd-programs.json)

[JSON Schema](../schema/program-activity-export.schema.json)

This separate, versioned feed holds links to individually reviewed public CrowdStream disclosures and program announcements. It does not update scope or rewards and is not part of the award-backed report export.

Join `entries[].program_id` to `programs[].id` in the Bugcrowd catalog. Use `entries[].id` to deduplicate imports. A CrowdStream disclosure keeps the same event ID if Bugcrowd changes the title slug in its permalink. Each entry contains an activity type, official source URL, nullable publication date and review date. The review date is not a substitute for an unknown publication date.

Coverage is separate from retained entries. Version 1 starts with both activity types marked `not_checked` in `manual_review_only` mode. An empty array means no reviewed entries are stored; it does not mean Bugcrowd published nothing. There is no live or scheduled collection.

## Updating the feed

Only add an individual official permalink that opens when signed out. A curator must confirm the activity type, date if known, and exact public engagement named by the source. Never infer the program from the display name or from a target. Do not copy announcement or disclosure bodies, payout data, identities, or signed-in content. Do not add a feed listing URL or an announcement tab as an individual event. If the permalink does not fit the supported patterns, leave it out until its public behavior and identity can be verified. Remove links from the feed if they are no longer public; a review date only attests to the recorded review, not current visibility.

Edit [the canonical input](../data/program-activity.json), then run:

```sh
python3 scripts/export_program_activity.py
python3 scripts/export_program_activity.py --check
python3 -m unittest discover -s tests -p test_program_activity.py
```

The exporter works offline and validates structure and program mapping, not live permissions or factual eligibility. Daily ingestion is a separate change and needs a documented or explicitly permitted source.
