# Are the studies in Cochrane reviews findable in PubMed or ClinicalTrials.gov?

DRAFT. Not peer reviewed. Study-to-reference matching not yet checked by a person.

## Abstract
**Background:** Searching fewer sources would save work if little were lost.
**Methods:** For Cochrane pairwise reviews we matched study names to the review's reference list in PubMed and asked
whether each study had a PubMed record or a linked ClinicalTrials.gov registration. The protocol set coverage as
sufficient only if the lower 95% confidence bound reached 95%.
**Results:** 590 reviews named 12,623 studies. Of 10,760 resolved
studies, 87.0% (95% CI 84.9 to 88.6) were present. PubMed alone held 86.0% (95% CI 84.1 to 87.7); linked registrations added
1.0% (95% CI 0.7 to 1.5). Counting unresolved studies as absent or present gave
74.1% to 88.9%.
**Conclusions:** The prespecified criterion was not met.

## Introduction
Simulation in Cochrane reviews found that restricting to PubMed changed some odds ratios materially [1]. Adding
registry searches found new trials without changing estimates on average [2]. We asked how many included studies the
two sources hold together.

## Methods
The protocol was published before the analysis; amendments are listed with it. A study name of the form "Surname year"
was matched to references with that first author and year. A study was present if a matched report had a PubMed ID in
PubMed's reference list, if its title was found in PubMed, or if it named a registration in a ClinicalTrials.gov
snapshot of 17 December 2026. Intervals are bootstrap intervals resampling reviews.

## Results
Present: 9,357 of 10,760. Without the amendment for registry-number study names: 86.8% (95% CI 84.9 to 88.5).
Cardiovascular reviews (81 by title): 85.9% (95% CI 77.4 to 92.2).

Of 1,403 absent studies, reference types were: journal-style or other 982; conference or abstract 306; thesis, report or web 78; registry entry 29; unpublished or personal 8. These types are assigned by simple text rules.

### Checks added after seeing the results
A citation-matching service recovered 17 of the absent studies. A looser author and title search
of 197 random absent studies found 2 likely PubMed records. The title search recovered
168 of 199 records known to be in PubMed (84.4%).

## Discussion
On this measure, about one resolved study in eight was held by neither source as linked here. Presence is not the same
as being retrieved by a search.

## Limitations
The registry contribution is probably understated: reviews list registrations as separate references, and these could
not be linked to studies named by author. The study therefore measures PubMed plus registrations named in a study's own
matched references. 1,863 studies were unresolved. Matching is unvalidated. Included
studies come from the reviews' own searches. Cochrane reviews may not represent other reviews.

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
