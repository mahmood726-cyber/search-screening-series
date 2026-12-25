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
