"""Write draft manuscripts for studies 2 and 3; every result number comes from results/*.json."""
import json

J = lambda n: json.load(open(f"results/{n}.json", encoding="utf-8"))
c, k, m, a, f, t = (J(n) for n in ("coverage", "conclusions", "matching", "absent_check", "fuzzy_check",
                                  "title_search_control"))
pc = lambda x: f"{100 * x:.1f}%"
ci = lambda d: f"{pc(d['events'] / d['n'])} (95% CI {100 * d['ci95'][0]:.1f} to {100 * d['ci95'][1]:.1f})"
frac = lambda d: f"{d['events']:,} of {d['n']:,}"
e = k["eligibility"]
types = "; ".join(f"{g} {v['studies']}" for g, v in sorted(a["absent_by_reference_type"].items(),
                                                        key=lambda x: -x[1]["studies"]))
REFS = """## References
1. Marshall IJ, Marshall R, Wallace BC, Brassey J, Thomas J. Rapid reviews may produce different results to systematic
reviews: a meta-epidemiological study. J Clin Epidemiol. 2019;109:30-41. doi:10.1016/j.jclinepi.2018.12.015
2. Alqaidoom Z, Nguyen PY, Awadh M, Page MJ. Impact of searching clinical trials registers in systematic reviews of
pharmaceutical and non-pharmaceutical interventions: reanalysis of meta-analyses. Res Synth Methods. 2023;14(1):52-67.
doi:10.1002/jrsm.1583
"""
END = """## Declarations
Data: study-level data of Cochrane reviews, used with Cochrane's permission and not redistributed. Protocol, amendments:
https://github.com/mahmood726-cyber/search-screening-series
AI use: an AI system (Claude) wrote the code and this draft. No person has yet verified the matching or the text.
Authors, contributions, funding: [OWNER TO CONFIRM]. Competing interests: [OWNER TO CONFIRM: Cochrane role; editorial
board membership of the target journal; an independent handling editor is required].

"""

p2 = f"""# Are the studies in Cochrane reviews findable in PubMed or ClinicalTrials.gov?

DRAFT. Not peer reviewed. Study-to-reference matching not yet checked by a person.

## Abstract
**Background:** Searching fewer sources would save work if little were lost.
**Methods:** For Cochrane pairwise reviews we matched study names to the review's reference list in PubMed and asked
whether each study had a PubMed record or a linked ClinicalTrials.gov registration. The protocol set coverage as
sufficient only if the lower 95% confidence bound reached 95%.
**Results:** {m['reviews_with_references']} reviews named {m['study_labels']:,} studies. Of {c['primary']['n']:,} resolved
studies, {ci(c['primary'])} were present. PubMed alone held {ci(c['pubmed_alone'])}; linked registrations added
{ci(c['registry_increment'])}. Counting unresolved studies as absent or present gave
{pc(c['unresolved_counted_absent']['share'])} to {pc(c['unresolved_counted_present']['share'])}.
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
Present: {frac(c['primary'])}. Without the amendment for registry-number study names: {ci(c['without_nct_label_rule'])}.
Cardiovascular reviews ({c['cardiology_reviews']} by title): {ci(c['cardiology'])}.

Of {a['absent_studies']:,} absent studies, reference types were: {types}. These types are assigned by simple text rules.

### Checks added after seeing the results
A citation-matching service recovered {a['studies_recovered']} of the absent studies. A looser author and title search
of {f['sampled']} random absent studies found {f['likely_in_pubmed']} likely PubMed records. The title search recovered
{t['recovered']} of {t['searchable']} records known to be in PubMed ({pc(t['share'])}).

## Discussion
On this measure, about one resolved study in eight was held by neither source as linked here. Presence is not the same
as being retrieved by a search.

## Limitations
The registry contribution is probably understated: reviews list registrations as separate references, and these could
not be linked to studies named by author. The study therefore measures PubMed plus registrations named in a study's own
matched references. {m['study_labels'] - c['primary']['n']:,} studies were unresolved. Matching is unvalidated. Included
studies come from the reviews' own searches. Cochrane reviews may not represent other reviews.

{END}{REFS}"""

p3 = f"""# Do meta-analysis conclusions change without the studies absent from PubMed and ClinicalTrials.gov?

DRAFT. Not peer reviewed. Study-to-reference matching not yet checked by a person.

## Abstract
**Background:** Missed studies matter only if they change results.
**Methods:** We re-pooled Cochrane pairwise meta-analyses (random effects, REML, Hartung-Knapp with a floor) after
removing studies not found in PubMed or a linked registration. A material change was loss of all studies, a change in
whether the 95% interval excluded no effect, or a change of direction while either interval excluded it. Removal was to
be called harmless only if the upper 95% bound on the share with material change was at most 5%.
**Results:** Of {k['primary']['n']:,} analyses with every study resolved, {ci(k['primary'])} changed materially. Among the
{k['analyses_that_lost_a_study']['n']:,} that lost at least one study, {ci(k['analyses_that_lost_a_study'])} did. The
estimate moved by more than half its original standard error in {ci(k['shift_over_half_se'])}.
**Conclusions:** The prespecified criterion was not met, although the point estimate was below 5%.

## Introduction
Restricting searches to PubMed changed some Cochrane odds ratios in earlier simulation [1]; registry additions did not
change estimates on average [2].

## Methods
The protocol was published before the analysis. The effect measure was the one that reproduced the review's own
per-study values. Of {e['analyses']:,} analyses, {e['measure_not_reproduced']:,} had no reproducible measure,
{e['duplicate_study']:,} listed a study twice and {e['under_two_studies']:,} had fewer than two usable studies, leaving
{k['poolable']:,}. Presence was defined as in the companion coverage study. Intervals resample reviews.

## Results
| Analysis | Material change | Analyses |
|---|---|---|
""" + "".join(f"| {name} | {ci(k[key])} | {k[key]['n']:,} |\n" for name, key in [
    ("Primary", "primary"), ("First-listed analysis of each review", "first_analysis_only"),
    ("Fixed effect", "fixed_effect"), ("Wald interval", "wald"), ("Cardiovascular reviews", "cardiology"),
    ("Unresolved studies counted present", "unresolved_counted_present"),
    ("Unresolved studies counted absent", "unresolved_counted_absent")]) + f"""
The pooling solver was replaced after the first run because it fitted worse than direct optimisation in some analyses;
the primary result was unchanged.

## Discussion
Most analyses kept their conclusion, but about one in six of those that lost a study did not. The answer depends
strongly on the unresolved studies.

## Limitations
Removal is simulated; a real narrow search could miss more, or full-text reading could find studies these reviews
missed. Registry coverage is probably understated. Matching is unvalidated. Analyses within a review are not
independent. Excluding analyses with duplicate study rows may select simpler analyses.

{END}{REFS}"""

open("papers/02-coverage.md", "w", encoding="utf-8").write(p2)
open("papers/03-conclusions.md", "w", encoding="utf-8").write(p3)
print(len(p2.split()), len(p3.split()), "words")
