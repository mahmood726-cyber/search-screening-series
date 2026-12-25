# How often does a trial's abstract give no result for an outcome that a meta-analysis used?

DRAFT. Not peer reviewed. The readings are by an AI system and have not yet been checked by a person.

## Abstract
**Background:** Judging a record by its abstract may miss data that exist only in the full report.
**Methods:** We drew 600 random (study, outcome) pairs with numbers in Cochrane pairwise meta-analyses and a
PubMed abstract. Two separate readings by the same AI model coded what each abstract reported about the outcome. The
prespecified criterion was that the lower 95% bound of the share with no result exceeded 20%.
**Results:** Of 571 judgeable pairs, 199 (34.8% (95% CI 30.6 to 38.9)) had no result for the outcome on both readings.
361 (63.2% (95% CI 58.7 to 67.9)) had no numbers. Agreement on result against no result was
high (kappa 0.943).
**Conclusions:** The criterion was met. Excluding a record because its abstract does not report an outcome is unsafe.

## Introduction
Meta-analyses need outcome data, and screeners usually see only titles and abstracts first. We measured how often an
abstract is silent about an outcome for which the review obtained numbers from that study.

## Methods
The threshold was published first, and the sampling code and reading instructions before any abstract was read.
Pairs were drawn from all eligible combinations. All matched PubMed abstracts of a study were read together. A pair
counted as having no result only if both readings coded the outcome as absent or named without a finding. Pairs that
either reading found too unclear were left out. Intervals are bootstrap intervals resampling reviews.

## Results
Reading A found no result in 35.3% (95% CI 31.1 to 39.7); reading B in 36.9% (95% CI 32.7 to 41.1).
Counting a pair if either reading said so gave 37.5% (95% CI 33.3 to 41.8).

Chosen after seeing the result: for the first-listed outcome of each review, no result in
13 of 54 (24.1%); for other outcomes, 186 of 517 (36.0%).

## Discussion
An abstract often does not show whether a study holds data for an outcome. This supports reading full reports when the
question is which studies have data. The study did not measure whether screeners in fact exclude on outcomes, or
whether full reports can be obtained.

## Limitations
The two readings share one model, so their agreement is not evidence of correctness. A person has not yet judged the
100-item check sample. Pairs come from included studies with a matched PubMed record. Large reviews contribute more
pairs. Outcome labels include harms and subgroup analyses. A study may report an outcome in a linked paper that the
review did not list. Cochrane reviews may not represent other reviews.

## Declarations
Data: study-level data of Cochrane reviews, used with Cochrane's permission and not redistributed. Protocol:
https://github.com/mahmood726-cyber/search-screening-series
AI use: an AI system (Claude) wrote the code, made both readings and drafted this text.
Authors, contributions, funding, competing interests: [OWNER TO CONFIRM].
