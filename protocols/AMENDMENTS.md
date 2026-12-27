# Amendments



## 2026-12-24, before any coverage, pooled or linkage result
- Parser fix (not a rule change): first-author surnames were misread when initials were spaced or followed by a space. First match run: 10,468 of 12,623 labels resolved.

## 2026-12-24, after the study 10 result, before any coverage or pooled result
- Flaw found: 6,127 references name an NCT number but only 55 attach to a study label, because registry entries do not
  begin with an author surname. Study 10 as frozen therefore rests on 52 pairs from 17 reviews (either route 44%,
  95% interval 35% to 54%; criterion not met). This is a small, selected sample and is not a sound estimate of linkage.
  A redesign will be a new, separately dated version that states this result was already seen.
- Studies 2 and 3, rule change: a study label that is itself an NCT number resolves to that registration.
  Such studies count as present if the registration is in the snapshot. This can only favour the narrow search,
  so results will be reported both with and without it.

## 2026-12-25, before any coverage or pooled result
- Title search (study 2): a positive control (100 records with known PubMed IDs) showed the phrase search recovered 73.
  A fallback requiring the title words in any order was added; the acceptance rule (same normalised title, year within 1)
  is unchanged. On a fresh sample it recovered 168 of 199 (84%). Some studies in PubMed will still be called absent,
  which works against the narrow search. Lookups ran on 25 December (a US holiday), partly outside NCBI's stated
  off-peak hours, at about 3 requests per second.
- Cardiology subgroup: fixed by keyword match on review titles (the pattern is CARDIO in code/presence.py):
  heart, cardi, coronary, myocardial, angina, hypertens, blood pressure, stroke, atrial, arrhythm, vascular, arter,
  aneurysm, thrombo, embol, lipid, cholesterol, statin.

## 2026-12-26, study 10 version 2: stopped at its accuracy check
The position rule added 734 pairs. Of 100 checked (one AI reading), 67 were the same study, 25 different and 8 could not
be told: 73% of judgeable pairs, below the 90% the protocol required. No recovery figure was computed for the added
pairs. Study 10 is reported as not answerable from these data.

## 2026-12-26, faults fixed after results
- Study 2's by-decade table read digits inside registry numbers as years (decades up to "2080s"). It now uses the
  label's year. The primary result and criterion are unchanged.
- Studies 2 and 3 were rerun. Study 3's estimates are unchanged; because the two analyses share one random stream,
  some bootstrap limits moved by up to 0.2 percentage points.
- Draft percentages are now computed from counts (one had been rounded twice: 34.8% for 199/571, which is 34.9%).

## 2026-12-26: reviews published 2021 or later (post hoc)

Proposed after the results of studies 2 and 3 were known, both of which failed their criteria. Studies 2, 3 and 4
will also be reported for Cochrane review versions published in 2021 or later, using the PubMed publication year.
Recorded before any result of this restriction, or any study 4 result, had been seen. The frozen primary analyses
stay primary; a criterion met only in this subgroup does not count as met.

## 2026-12-26: study 4, after its results were seen

- The type rule for conference abstracts matched "suppl" inside words such as "supplements". Results are reported as
  frozen, with the corrected count beside them.
- An allowance for title-search misses was added as a rough post hoc figure.
- The lookup script was changed after the protocol was frozen, during the run: Europe PMC first, and only title and
  date requested from Crossref. The matching rule did not change.

## 2026-12-27: study 12a, after its results were seen

The criterion was not met. The count of records per review treats a record identified by PubMed ID in one service and
by DOI in another as two, so it is an upper estimate.
