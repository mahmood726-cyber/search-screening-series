"""Post hoc breakdown and draft for study 6; numbers come from the result file and readings."""
import json
import pyreadr

sample = json.load(open("data/study6/sample.json", encoding="utf-8"))
reviews = json.load(open("data/reviews.json", encoding="utf-8"))
r = json.load(open("results/abstract_outcomes.json"))
A, B = {}, {}
for i in range(1, 7):
    A.update(json.load(open(f"data/study6/A{i}.json")))
    B.update(json.load(open(f"data/study6/B{i}.json")))

first = {}
for x in sample:
    cd = x["review"]
    if cd not in first:
        d = next(iter(pyreadr.read_r(reviews[cd]["file"]).values()))
        d = d.sort_values(["Analysis.group", "Analysis.number"])
        first[cd] = str(d["Analysis.name"].iloc[0])
post = {}
for name, keep in (("first_listed_outcome", True), ("other_outcomes", False)):
    ids = [str(x["id"]) for x in sample if (x["outcome"] == first[x["review"]]) == keep]
    ids = [i for i in ids if A[i] != "U" and B[i] != "U"]
    post[name] = {"n": len(ids), "no_result_both": sum(A[i] in "MA" and B[i] in "MA" for i in ids)}
json.dump(post, open("results/abstract_outcomes_posthoc.json", "w"), indent=1)
print(post)

pc = lambda d: f"{100 * d['events'] / d['n']:.1f}% (95% CI {100 * d['ci95'][0]:.1f} to {100 * d['ci95'][1]:.1f})"
raw = lambda d: f"{d['no_result_both']} of {d['n']} ({100 * d['no_result_both'] / d['n']:.1f}%)"
p = r["primary_no_result_both"]
open("papers/06-abstract-outcomes.md", "w", encoding="utf-8").write(f"""# How often does a trial's abstract give no result for an outcome that a meta-analysis used?

DRAFT. Not peer reviewed. The readings are by an AI system and have not yet been checked by a person.

## Abstract
**Background:** Judging a record by its abstract may miss data that exist only in the full report.
**Methods:** We drew {r['sampled']} random (study, outcome) pairs with numbers in Cochrane pairwise meta-analyses and a
PubMed abstract. Two separate readings by the same AI model coded what each abstract reported about the outcome. The
prespecified criterion was that the lower 95% bound of the share with no result exceeded 20%.
**Results:** Of {r['judgeable']} judgeable pairs, {p['events']} ({pc(p)}) had no result for the outcome on both readings.
{r['no_numbers_both']['events']} ({pc(r['no_numbers_both'])}) had no numbers. Agreement on result against no result was
high (kappa {r['kappa_result_vs_none']}).
**Conclusions:** The criterion was met. An abstract's silence about an outcome is a poor guide to whether the study has
data for it.

## Introduction
Cochrane guidance says that studies should be included whether or not they report outcome data [1]. Reporting guidance
asks trial abstracts to give results for the primary outcome and harms [2], and missing outcome data already affect
many Cochrane reviews [3]. Screeners usually see only titles and abstracts first. We measured how often an abstract is
silent about an outcome for which the review obtained numbers from that study.

## Methods
The threshold was published first, and the sampling code and reading instructions before any abstract was read.
Pairs were drawn from all eligible combinations. All matched PubMed abstracts of a study were read together. A pair
counted as having no result only if both readings coded the outcome as absent or named without a finding. Pairs that
either reading found too unclear were left out. Intervals are bootstrap intervals resampling reviews.

## Results
Reading A found no result in {pc(r['reader_A'])}; reading B in {pc(r['reader_B'])}.
Counting a pair if either reading said so gave {pc(r['no_result_either'])}.

Chosen after seeing the result: for the first-listed outcome of each review, no result in
{raw(post['first_listed_outcome'])}; for other outcomes, {raw(post['other_outcomes'])}.

## Discussion
An abstract often does not show whether a study holds data for an outcome. This supports reading full reports when the
question is which studies have data, and it agrees with the guidance not to select studies on reported outcomes [1].
The study did not measure whether screeners in fact exclude on outcomes, or
whether full reports can be obtained.

## Limitations
The two readings share one model, so their agreement is not evidence of correctness. A person has not yet judged the
100-item check sample. Pairs come from included studies with a matched PubMed record. Large reviews contribute more
pairs. Outcome labels include harms and subgroup analyses. A study may report an outcome in a linked paper that the
review did not list. Cochrane reviews may not represent other reviews.

## References
1. McKenzie JE, Brennan SE, Ryan RE, Thomson HJ, Johnston RV, Thomas J. Chapter 3: Defining the criteria for including studies
and how they will be grouped for the synthesis. In: Higgins JPT, Thomas J, Chandler J, et al., editors. Cochrane
Handbook for Systematic Reviews of Interventions, version 6.5. Cochrane; 2024.
https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-03
2. Hopewell S, Clarke M, Moher D, Wager E, Middleton P, Altman DG, et al. CONSORT for reporting randomized controlled
trials in journal and conference abstracts: explanation and elaboration. PLoS Med. 2008;5(1):e20.
doi:10.1371/journal.pmed.0050020
3. Kirkham JJ, Dwan KM, Altman DG, Gamble C, Dodd S, Smyth R, et al. The impact of outcome reporting bias in randomised
controlled trials on a cohort of systematic reviews. BMJ. 2010;340:c365. doi:10.1136/bmj.c365

## Declarations
Data: study-level data of Cochrane reviews, used with Cochrane's permission and not redistributed. Protocol:
https://github.com/mahmood726-cyber/search-screening-series
AI use: an AI system (Claude) wrote the code, made both readings and drafted this text.
Authors, contributions, funding, competing interests: [OWNER TO CONFIRM].
""")
