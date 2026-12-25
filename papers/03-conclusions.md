# Do meta-analysis conclusions change without the studies absent from PubMed and ClinicalTrials.gov?

DRAFT. Not peer reviewed. Study-to-reference matching not yet checked by a person.

## Abstract
**Background:** Missed studies matter only if they change results.
**Methods:** We re-pooled Cochrane pairwise meta-analyses (random effects, REML, Hartung-Knapp with a floor) after
removing studies not found in PubMed or a linked registration. A material change was loss of all studies, a change in
whether the 95% interval excluded no effect, or a change of direction while either interval excluded it. Removal was to
be called harmless only if the upper 95% bound on the share with material change was at most 5%.
**Results:** Of 5,582 analyses with every study resolved, 4.9% (95% CI 3.8 to 6.1) changed materially. Among the
1,587 that lost at least one study, 17.4% (95% CI 14.3 to 21.3) did. The
estimate moved by more than half its original standard error in 11.0% (95% CI 9.1 to 13.0).
**Conclusions:** The prespecified criterion was not met, although the point estimate was below 5%.

## Introduction
Restricting searches to PubMed changed some Cochrane odds ratios in earlier simulation [1]; registry additions did not
change estimates on average [2].

## Methods
The protocol was published before the analysis. The effect measure was the one that reproduced the review's own
per-study values. Of 21,048 analyses, 752 had no reproducible measure,
3,154 listed a study twice and 7,727 had fewer than two usable studies, leaving
9,415. Presence was defined as in the companion coverage study. Intervals resample reviews.

## Results
| Analysis | Material change | Analyses |
|---|---|---|
| Primary | 4.9% (95% CI 3.8 to 6.1) | 5,582 |
| First-listed analysis of each review | 4.4% (95% CI 1.9 to 7.3) | 206 |
| Fixed effect | 4.0% (95% CI 3.1 to 4.9) | 5,582 |
| Wald interval | 4.7% (95% CI 3.6 to 5.8) | 5,582 |
| Cardiovascular reviews | 3.5% (95% CI 1.3 to 7.0) | 791 |
| Unresolved studies counted present | 3.6% (95% CI 2.9 to 4.5) | 9,415 |
| Unresolved studies counted absent | 15.9% (95% CI 12.8 to 19.3) | 9,415 |

The pooling solver was replaced after the first run because it fitted worse than direct optimisation in some analyses;
the primary result was unchanged.

## Discussion
Most analyses kept their conclusion, but about one in six of those that lost a study did not. The answer depends
strongly on the unresolved studies.

## Limitations
Removal is simulated; a real narrow search could miss more, or full-text reading could find studies these reviews
missed. Registry coverage is probably understated. Matching is unvalidated. Analyses within a review are not
independent. Excluding analyses with duplicate study rows may select simpler analyses.

## Declarations
Data: study-level data of Cochrane reviews, used with Cochrane's permission and not redistributed. Protocol, amendments:
https://github.com/mahmood726-cyber/search-screening-series
AI use: an AI system (Claude) wrote the code and this draft. No person has yet verified the matching or the text.
Authors, contributions, funding: [OWNER TO CONFIRM]. Competing interests: [OWNER TO CONFIRM: Cochrane role; editorial
board membership of the target journal; an independent handling editor is required].

## References
1. Marshall IJ, Marshall R, Wallace BC, Brassey J, Thomas J. Rapid reviews may produce different results to systematic
reviews: a meta-epidemiological study. J Clin Epidemiol. 2019;109:30-41. doi:10.1016/j.jclinepi.2018.12.015
2. Alqaidoom Z, Nguyen PY, Awadh M, Page MJ. Impact of searching clinical trials registers in systematic reviews of
pharmaceutical and non-pharmaceutical interventions: reanalysis of meta-analyses. Res Synth Methods. 2023;14(1):52-67.
doi:10.1002/jrsm.1583
