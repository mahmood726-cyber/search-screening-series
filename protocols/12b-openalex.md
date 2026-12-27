# Study 12b: does adding OpenAlex reach 95% coverage? (frozen v1, 2026-12-27, post hoc)

## What was known before freezing
This test was chosen after seeing that the earlier ones failed, to try to reach the bar. It is post hoc.
- PubMed + ClinicalTrials.gov: 87.0% of 10,760 studies; 1,403 missing.
- Adding Europe PMC and Crossref: 91.7%. Citation chasing alone: 89.2%.
- Crossref, Europe PMC and chasing together: 571 of the missing found, 92.3% (computed 27 December from the
  existing lookups; not previously reported). At least 295 of the remaining 832 would be needed to reach 95%.
- No study had been searched for in OpenAlex. A few test requests (not study titles) were made to read its limits.

## Source
OpenAlex works API, with a free key.

## Matching
As in study 4: any reference of the study found with the same normalised title and a year within 1, or a DOI
printed in the reference that OpenAlex resolves. The rule is not loosened.

## Outcomes
Two, both reported whatever they show. Bar for each: lower 95% bound of coverage at least 95%.
1. PubMed + ClinicalTrials.gov + OpenAlex (one extra source).
2. PubMed + ClinicalTrials.gov + Europe PMC + Crossref + citation chasing + OpenAlex (everything tested).
Review-cluster bootstrap, 2,000 draws, seed 20261227. Positive control: the same 200 references as study 4.
No further source will be added to these two outcomes after their results are seen.

## Limits
Finding a known title does not show that a topic search would retrieve it. Coverage is therefore an upper limit,
and it says nothing about how many records a reviewer would have to screen.
