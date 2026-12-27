# How much of the evidence in Cochrane reviews do free sources hold? A meta-research study with prespecified thresholds

DRAFT. Not peer reviewed. No person has yet checked the study matching, the citation readings or this text.

## Abstract
**Background:** Systematic reviews search several databases, some by subscription. Searching only free sources could
save money and work if little were lost.

**Methods:** We took the studies included in Cochrane pairwise reviews and asked whether PubMed or ClinicalTrials.gov
held them, whether removing those held by neither changed meta-analysis results, and whether Europe PMC, Crossref or
one round of citation chasing supplied the rest. Coverage was to be sufficient only if the lower 95% confidence limit
reached 95%. Removal of studies was to be harmless only if the upper limit on materially changed meta-analyses was at
most 5%. Intervals are bootstrap intervals resampling reviews.

**Results:** Of 10,760 resolved studies in 570 reviews, PubMed or ClinicalTrials.gov held 87.0% (95% CI 84.9 to 88.6).
Removing the others materially changed 4.9% (95% CI 3.9 to 6.1) of 5,582 meta-analyses, and
17.4% (95% CI 14.3 to 21.2) of those that lost a study. Coverage was 91.7% (95% CI 90.1 to 93.1) after adding
Europe PMC and Crossref, and 89.2% (95% CI 87.3 to 90.8) after citation chasing.

**Conclusions:** No combination tested met the coverage criterion, and removal did not meet the harmlessness criterion,
although only narrowly. These free sources are not a demonstrated replacement for a conventional search.

## What this adds
- Coverage and effect on results were judged against thresholds published before the main analyses.
- Most meta-analyses were unchanged, but about one in six that lost a study changed materially.
- A third free source and citation chasing did not close the coverage gap.

## Introduction
Whether systematic reviews need to search as widely as they do is disputed. In 50 Cochrane reviews, searching beyond
PubMed had a modest effect on results [1]. Across 60 Cochrane reviews, some abbreviated searches were acceptable if
users tolerated a small risk of a changed conclusion, but not for decisions needing high certainty [2]. Simulation also
found that rapid review methods can change results [3]. Studies of database combinations have recommended several
sources, including subscription databases, to reach high recall [4,5]. Registry searches can add trials [6], and
citation searching usually adds some records [7,8].

We asked a narrower, practical question: could a reviewer rely on sources that need no subscription? We expected that
they could, and set thresholds under which that expectation would fail.

## Methods
### Design and protocols
This is a meta-research study, reported with reference to guidance for meta-epidemiological studies [9]. Protocols for
coverage, effect on results and third sources were published in a public repository before the corresponding results.
The citation-chasing analysis was designed after the first two criteria had failed and used the same reviews; its
protocol was published before any missing study was looked up, but it is post hoc and exploratory.

### Data
We used study-level data from Cochrane pairwise reviews (one data file per review identifier) and each review's
reference list in PubMed. Review data are used with permission and are not redistributed.

### Matching studies to references
A study label of the form "Surname year" was matched to references with that first author and year. Labels with no
match, or lettered labels sharing matches, were unresolved. A label that was itself a registration number resolved to
that registration (an amendment; results are also given without it).

### Presence
A study was held if a matched report had a PubMed ID in PubMed's reference list, if its title was found in PubMed
(same normalised title, year within 1), or if it named a registration present in a ClinicalTrials.gov snapshot dated
17 December 2026. Holding a record does not show that a search strategy would retrieve it, so these figures favour
the free sources.

### Effect on results
For analyses with every study resolved, we reproduced the review's effect measure, pooled by random effects (REML,
Hartung-Knapp with a variance factor floored at 1), and pooled again without absent studies. A material change was
loss of all studies, a change in whether the 95% interval excluded no effect, or a change of direction while either
interval excluded it.

### Third sources and citation chasing
Every reference of each absent study was searched in Europe PMC and Crossref by title and year (and DOI in Crossref).
For citation chasing, the seeds were all studies PubMed held, which assumes a narrow search would retrieve every one.
We took one round of reference lists (Europe PMC, Crossref) and citing articles (OpenCitations).

## Results
### Coverage
Of 12,623 study labels in 590 reviews, 10,760 were resolved. PubMed
alone held 86.0% (95% CI 84.1 to 87.7). ClinicalTrials.gov added 1.0% (95% CI 0.7 to 1.5). Together they held 87.0% (95% CI 84.9 to 88.6).
Without the registration-number amendment the figure was 86.8% (95% CI 84.9 to 88.5). Counting unresolved studies
as absent or present gave 74.1% to 88.9%. In
cardiovascular reviews coverage was 85.9% (95% CI 77.4 to 92.2).

![Coverage by combination of sources](figures/coverage.png)

**Figure 1.** Included studies held or found by each combination, with the 95% bar.

### What was missing
1,403 studies were held by neither source. Europe PMC held 8 of them and Crossref
515.

| Type of missing study, by text rules | Studies | Held by Crossref |
|---|---|---|
| journal article | 994 | 431 |
| conference abstract | 296 | 67 |
| thesis or dissertation | 51 | 0 |
| report, book or web page | 13 | 2 |
| other trial registry | 1 | 0 |
| unpublished or personal | 6 | 0 |
| other | 42 | 15 |

An AI reader agreed with these rules in 51 of 57 judgeable items of 60 sampled.
The rules wrongly classed some articles with words such as "supplements" as conference abstracts; correcting this
changes that row from 296 to 274. In
332 reviews with both kinds of study, missing studies had a median size
0.83 times that of held studies (95% CI
0.76 to 0.88).

### Citation chasing
Chasing found 17.5% (95% CI 14.8 to 20.5) of the missing studies: 9.8% in reference lists and
9.6% among citing articles. The same method found 78.2% (95% CI 75.8 to 80.3) of PubMed-held
studies from their companions. It returned a median of 1,297 records per review
(interquartile range 642 to 2,463;
an upper estimate, because a record can be counted twice). We did not test chasing and Crossref together. Even with no
overlap between what each found, their combined coverage could not exceed 94.0%.

### Effect on results
Of 21,048 analyses, 752 had no reproducible effect measure,
3,154 listed a study twice and 7,727 had fewer than two usable studies, leaving
9,415. Of these, 5,582 had every study resolved.

| Analysis | Material change (95% CI) | Analyses |
|---|---|---|
| Primary | 4.9% (95% CI 3.9 to 6.1) | 276/5,582 |
| First-listed analysis of each review | 4.4% (95% CI 1.9 to 7.3) | 9/206 |
| Fixed effect | 4.0% (95% CI 3.2 to 4.9) | 223/5,582 |
| Wald interval | 4.7% (95% CI 3.6 to 5.8) | 262/5,582 |
| Cardiovascular reviews | 3.5% (95% CI 1.3 to 6.8) | 28/791 |
| Unresolved studies counted present | 3.6% (95% CI 2.9 to 4.5) | 343/9,415 |
| Unresolved studies counted absent | 15.9% (95% CI 12.8 to 19.2) | 1,494/9,415 |
| Analyses that lost a study | 17.4% (95% CI 14.3 to 21.2) | 276/1,587 |

The estimate moved by more than half its original standard error in 11.0% (95% CI 9.2 to 12.9).

## Discussion
PubMed and ClinicalTrials.gov held most included studies, and most meta-analyses kept their conclusion without the
rest. Neither finding met the standard we set in advance.

**The verdict on results depends on the threshold.** The point estimate of 4.9% was below our 5% limit;
the upper confidence limit was not. A 10% margin, as used in one earlier study [2], would have been met. The share
among analyses that lost a study, 17.4%, is the figure that matters when a reviewer
cannot know in advance which analyses will lose one.

**Comparison with earlier work.** Our finding that most results survive agrees with earlier studies [1,2]. Those studies
differ from ours in sources, review selection and definitions of change, so the figures are not directly comparable.

**Third sources.** Europe PMC added almost nothing to PubMed. Crossref held more, but it is a register of DOIs rather
than a screening database, so its figure overstates what a topic search would achieve. Citation chasing added little
and returned many records.

**Implications.** Reviewers who use only these sources should say so and should not assume that conclusions are
unaffected. The results do not show which subscription database would close the gap, and we did not test one.

### Limitations
- Matching of studies to references is unvalidated, and 1,863 studies were unresolved. The
  effect of unresolved studies on results is large.
- Title searches miss records. In a positive control the PubMed title search recovered 168 of
  199 known records. Checks added after the results found 17 of the absent studies
  by citation matching, and 2 likely records in a looser search of 197 of them.
- CENTRAL, Embase, Google Scholar and regional databases were not tested.
- The registry contribution is probably understated, because registrations listed as separate references could not be
  linked to studies named by author.
- The reference standard is what the reviews included. Studies they missed are invisible here.
- Removal of studies was simulated. Risk of bias in missing studies was not compared.
- Analyses within a review are not independent; intervals resample reviews.
- Cochrane reviews may not represent other reviews.

## Conclusions
In Cochrane pairwise reviews, the free sources we tested did not reach the coverage we required, and removing what
PubMed and ClinicalTrials.gov lacked was not shown to be harmless. The case for replacing a conventional search with
these sources has not been made.

## Declarations
**Data and code:** https://github.com/mahmood726-cyber/search-screening-series holds protocols, amendments, code and
summary results. Study-level review data are not redistributed.
**AI use:** an AI system (Claude) wrote the code and this draft and read the sampled citations. No person has verified
them.
**Authors, contributions, funding:** [OWNER TO CONFIRM]
**Competing interests:** [OWNER TO CONFIRM: Cochrane role and permission; editorial board membership of the target
journal; handling by an independent editor]

## References
1. Halladay CW, Trikalinos TA, Schmid IT, Schmid CH, Dahabreh IJ. Using data sources beyond PubMed has a modest impact on the results of systematic reviews of therapeutic interventions. J Clin Epidemiol. 2015;68(9):1076-84. doi:10.1016/j.jclinepi.2014.12.017
2. Nussbaumer-Streit B, Klerings I, Wagner G, et al. Abbreviated literature searches were viable alternatives to comprehensive searches: a meta-epidemiological study. J Clin Epidemiol. 2018;102:1-11. doi:10.1016/j.jclinepi.2018.05.022
3. Marshall IJ, Marshall R, Wallace BC, Brassey J, Thomas J. Rapid reviews may produce different results to systematic reviews: a meta-epidemiological study. J Clin Epidemiol. 2019;109:30-41. doi:10.1016/j.jclinepi.2018.12.015
4. Bramer WM, Rethlefsen ML, Kleijnen J, Franco OH. Optimal database combinations for literature searches in systematic reviews: a prospective exploratory study. Syst Rev. 2017;6(1):245. doi:10.1186/s13643-017-0644-y
5. Goossen K, Tenckhoff S, Probst P, et al. Optimal literature search for systematic reviews in surgery. Langenbecks Arch Surg. 2018;403(1):119-129. doi:10.1007/s00423-017-1646-x
6. Alqaidoom Z, Nguyen PY, Awadh M, Page MJ. Impact of searching clinical trials registers in systematic reviews of pharmaceutical and non-pharmaceutical interventions: reanalysis of meta-analyses. Res Synth Methods. 2023;14(1):52-67. doi:10.1002/jrsm.1583
7. Hirt J, Nordhausen T, Appenzeller-Herzog C, Ewald H. Citation tracking for systematic literature searching: a scoping review. Res Synth Methods. 2023;14(3):563-579. doi:10.1002/jrsm.1635
8. Hirt J, Nordhausen T, Fuerst T, Ewald H, Appenzeller-Herzog C. Guidance on terminology, application, and reporting of citation searching: the TARCiS statement. BMJ. 2024;385:e078384. doi:10.1136/bmj-2023-078384
9. Murad MH, Wang Z. Guidelines for reporting meta-epidemiological methodology research. Evid Based Med. 2017;22(4):139-142. doi:10.1136/ebmed-2017-110713
