# Study 4: what is in neither PubMed nor ClinicalTrials.gov? (frozen v1, 2026-12-26)

## What was known before freezing
- Study 2: 1,403 of 10,760 resolved studies were in neither source; coverage 87.0%, below the 95% bar.
- A later check of those studies sorted their citations roughly by keyword (306 conference or abstract, 982
  journal-style or other, 78 thesis, report or web, 29 registry entry, 8 unpublished or personal) and about a dozen
  citations were read by eye.
- A fuzzy search found about 1% of a sample of them in PubMed after all.
- No study from this set had been searched for in Europe PMC or Crossref, and no sample sizes had been compared.
- This study was outlined, not preregistered, in outlines.md. It is now frozen with a criterion.

## Question
Would adding one more free source close the gap that study 2 found?

## Set
The studies classed "absent" by study 2 (code/presence.py, with its amendments). Their status is not re-judged.

## Sources tested
Europe PMC (REST search) and Crossref (works query). Both free, no key. OpenAlex is not tested: its free allowance
without a key is too small for this job. A study counts as held by a source if any of its references is found there
with the same normalised title and a year within 1 (the rule used for PubMed in study 2). A DOI already printed in a
reference counts for Crossref if Crossref resolves it.

## Primary outcome and criterion
For each source: coverage = (studies present in study 2, plus absent studies the source holds) / resolved studies.
**A source "closes the gap" only if the lower 95% bound of this coverage is at least 95%** (study 2's own bar).
The same is reported for both sources together. Intervals: review-cluster bootstrap, 2,000 draws, seed 20261226.

## Positive control
200 references that carry a PubMed ID, drawn at random (seed 20261226), searched in each source in the same way.
The share found is reported beside each result. Coverage is not adjusted upward for missed controls.

## Secondary
- Type of citation, by fixed rules applied in this order; a study with several citations takes the first type that any
  of them meets: journal article (a volume and page pattern, and no conference wording); conference abstract
  (abstract, congress, conference, meeting, symposium, proceedings, supplement); thesis or dissertation; report,
  book or web page; other trial registry entry (ISRCTN, EudraCT or EUCTR, ACTRN, ChiCTR, UMIN, CTRI, IRCT, DRKS,
  NTR); unpublished or personal communication; other. Share of each type held by each source.
- Size: within each review that has both, the median participants of absent studies divided by the median of present
  studies (participants = largest experimental plus control total for the study in any analysis of that review);
  the median of these ratios, with a bootstrap interval.
- Publication decade of the study label.

## Checks and limits
The type rules are checked on 60 random absent studies by an AI reader, reported as an AI check; a sheet is left for
a person. Finding a title in a source does not show that a topic search of that source would retrieve it, so every
coverage figure here is an upper limit on what adding the source could give. Risk of bias is not available in the
study-level data and is not compared (the outline had listed it).
