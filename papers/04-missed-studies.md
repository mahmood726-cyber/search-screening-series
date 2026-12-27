# Studies in Cochrane reviews that PubMed and ClinicalTrials.gov do not hold: does a third free source find them?

DRAFT. Not peer reviewed. Matching and type readings not yet checked by a person.

## Abstract
**Background:** PubMed and ClinicalTrials.gov together held 87.0% (95% CI 84.9 to 88.6) of studies included in Cochrane
pairwise reviews, below a prespecified bar of 95%.
**Methods:** We searched Europe PMC and Crossref for every reference of the 1,403 studies held by neither. A source
closed the gap if the lower 95% confidence bound of combined coverage reached 95%.
**Results:** Europe PMC held 8 of the missing studies and Crossref 515.
Coverage became 87.0% (95% CI 85.0 to 88.8) with Europe PMC, 91.7% (95% CI 90.1 to 93.1) with Crossref, and 91.7% (95% CI 90.1 to 93.1) with
both.
**Conclusions:** Neither source, alone or together, closed the gap.

## Introduction
Restricting searches to PubMed has changed some review results in simulation [1], and registry searches have found
additional trials [2]. We asked what the two sources miss and whether another free source would supply it.

## Methods
The protocol was published before any lookup. A source held a study if it returned a record with the same normalised
title and a year within 1, or, for Crossref, if the reference's DOI resolved. A positive control of
200 references with PubMed IDs tested the title search without DOIs. Citation types were
assigned by fixed text rules. Intervals resample reviews.

## Results
| Source | Coverage with PubMed and ClinicalTrials.gov | Positive control found |
|---|---|---|
| Europe PMC | 87.0% (95% CI 85.0 to 88.8) | 172 of 200 |
| Crossref | 91.7% (95% CI 90.1 to 93.1) | 159 of 200 |
| Both | 91.7% (95% CI 90.1 to 93.1) | 182 of 200 |

| Type of missing study (by rule) | Studies | In Europe PMC | In Crossref |
|---|---|---|---|
| journal article | 994 (70.8%) | 5 | 431 |
| conference abstract | 296 (21.1%) | 1 | 67 |
| thesis or dissertation | 51 (3.6%) | 0 | 0 |
| report, book or web page | 13 (0.9%) | 0 | 2 |
| other trial registry | 1 (0.1%) | 0 | 0 |
| unpublished or personal | 6 (0.4%) | 0 | 0 |
| other | 42 (3.0%) | 2 | 15 |

In 332 reviews with both kinds of study, the median size of missing studies was
0.83 times that of present studies (95% CI 0.76 to
0.88).

**Check of the type rules.** An AI reader agreed with the rule in 51 of 57 judgeable items of
60 sampled. One fault: "suppl" also matched words such as "supplements". Correcting it after the analysis
changes conference abstracts from 296 to 274.
The table shows the rules as frozen. Trial registry records were also often classed as reports or abstracts.

**Allowance for search misses (post hoc, rough).** The two title searches together found 91.0% of the
control references. Dividing the number of missing studies found by that share gives coverage of about
92.2%, still below 95%.

**Follow-up: one round of citation chasing (post hoc, own published protocol).** Seeds were every study PubMed
holds, so this is the best case for a narrow search. Reference lists and citing articles found
17.5% (95% CI 14.8 to 20.5) of the missing studies. Coverage became 89.2% (95% CI 87.3 to 90.8), short of the 95% bar. In a
positive control, the same method found 78.2% (95% CI 75.8 to 80.3) of PubMed-held studies. It returned a median of
1,297 records per review (an upper estimate, because one record can be counted twice).

## Discussion
Europe PMC added almost nothing. Crossref added more but left a gap. By the rules, most missing studies were journal
articles rather than unpublished work. A source holding a record does not mean a topic search would retrieve it, and
Crossref is a register of DOIs rather than a screening database. So these results do not show that adding Crossref
would give a usable search. All reviews with a known publication year were published in 2023 or later, so restricting
to recent reviews changes nothing. Risk of bias in the missing studies was not compared.

## References
1. Marshall IJ, Marshall R, Wallace BC, Brassey J, Thomas J. Rapid reviews may produce different results to systematic
reviews: a meta-epidemiological study. J Clin Epidemiol. 2019;109:30-41. doi:10.1016/j.jclinepi.2018.12.015
2. Alqaidoom Z, Nguyen PY, Awadh M, Page MJ. Impact of searching clinical trials registers in systematic reviews of
pharmaceutical and non-pharmaceutical interventions: reanalysis of meta-analyses. Res Synth Methods. 2023;14(1):52-67.
doi:10.1002/jrsm.1583

## Declarations
Data: study-level data of Cochrane reviews, used with Cochrane's permission and not redistributed. Protocol, amendments
and code: https://github.com/mahmood726-cyber/search-screening-series
AI use: an AI system (Claude) wrote the code and this draft and read the sampled citations. No person has verified them.
Authors, contributions, funding: [OWNER TO CONFIRM]. Competing interests: [OWNER TO CONFIRM: Cochrane role; editorial
board membership of the target journal; an independent handling editor is required].
