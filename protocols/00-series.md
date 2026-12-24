# Common rules (v1, 2026-12-24)

## What was known before freezing
- An earlier run by this team (2026-11-28; other data, 42 health reviews, coverage not search success) found
  93.5% of included studies in PubMed, 0.3% only in Europe PMC, 6.2% in neither. ClinicalTrials.gov was not checked.
- Published work reports that PubMed-only searching changes some meta-analyses (PMC6524137) and that registry
  searching adds trials without changing interpretation (PMC10087877). This is not a full literature review.
- Before freezing we looked only at counts and file structure: 595 data files, 12,748 study labels summed over files,
  21,288 analyses, and that PubMed records of Cochrane reviews carry reference lists with PubMed IDs (one review opened).
  No coverage, pooled or linkage result for these studies had been computed.
- The team expects the narrow approach to work. The thresholds below are how it can fail.

## Data
Study-level data of Cochrane pairwise reviews (Pairwise70), used with Cochrane's permission; reference lists from
PubMed and Crossref; a ClinicalTrials.gov (AACT) snapshot dated 2026-12-17. One data file per review ID (latest version).

## Matching a study label to its references (studies 2, 3, 6, 10)
Label "Surname YEAR[letter]" matches a reference of the same review whose first author's surname (case, accents and
punctuation ignored) and publication year both equal the label's. Several matches are all kept as reports of the study.
Lettered labels (2001a, 2001b) sharing matches are unresolved. No match is unresolved.
Matching error is measured on 200 random resolved studies and 100 unresolved, checked without sight of coverage
status. An AI check is reported as an AI check; no paper is called validated until people have repeated it.

## Statistics
95% intervals by bootstrap resampling of reviews (2,000 draws, seed 20261224). Cardiology (Cochrane Heart,
Hypertension, Stroke and Vascular topics, classed from titles before outcomes are computed) is a prespecified subgroup.
Failures to meet a threshold are reported as failures. Thresholds are not changed after results.
