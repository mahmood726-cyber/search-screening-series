# Study 10, version 2: can registrations and publications be linked? (frozen 2026-12-26)

## What was known before freezing
Version 1 (10-linkage.md) was run. It used only 52 pairs from 17 reviews, because registry entries do not begin with
an author name and so did not attach to study names. Its result (either route 44%, 95% interval 35% to 54%,
criterion not met) has been seen. Version 1 stays as the record; this version changes how pairs are built.
Reference lists of three reviews were read to design the rule below. No route result under this rule has been computed.

## Pairs (NCT number, PubMed ID)
- Version 1 pairs: both given by references matched to one study name.
- Added: a reference that names exactly one NCT number, is matched to no study name, and comes immediately after a
  reference matched to a study, where the next reference is not another unmatched registry entry. It is paired with the
  PubMed IDs of that study's matched references. Runs of registry entries (usually ongoing studies) are not used.

## Check of the added pairs, before any recovery figure is reported
100 added pairs drawn at random (seed 20261226). For each, the registry entry's title and the publication's citation
are read, with the registry record's title, and judged "same study", "different" or "cannot tell". The reading is by an
AI system that is not shown which route recovers the pair; a sheet is left for a person.
**If fewer than 90% of judgeable pairs are "same study", the added pairs are not used and the study is reported as
not answerable from these data.**

## Outcome and criterion (unchanged from version 1)
Share of pairs recovered by (a) the PubMed record's databank or abstract NCT number, (b) the ClinicalTrials.gov
snapshot's study_references table, (c) either. Linkage is adequate only if the lower 95% bound for (c) is at least 90%.
Intervals resample reviews (2,000 draws, seed 20261224).

## Also reported
Version 1 pairs and added pairs separately.

## Limits
Pairs depend on reference order; the check measures how often that is wrong, not which pairs are missed. A registration
may be linked to the study but not to the particular publication; such a pair counts as not recovered.
