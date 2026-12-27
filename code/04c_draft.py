"""Draft manuscript for study 4; result numbers come from results/*.json."""
import json

J = lambda n: json.load(open(f"results/{n}.json", encoding="utf-8"))
m, t, c = J("missed"), J("missed_type_check"), J("coverage")
pc = lambda a, b: f"{100 * a / b:.1f}%"
ci = lambda d: f"{pc(d['events'], d['n'])} (95% CI {100 * d['ci95'][0]:.1f} to {100 * d['ci95'][1]:.1f})"
A = m["absent_studies"]
e, x, b, size = m["epmc"], m["crossref"], m["both"], m["size"]
names = ["journal article", "conference abstract", "thesis or dissertation", "report, book or web page",
         "other trial registry", "unpublished or personal", "other"]
table = "\n".join(f"| {n} | {v['studies']:,} ({pc(v['studies'], A)}) | {v['epmc']} | {v['crossref']} |"
                  for n, v in ((n, m["types"][n]) for n in names))
allowance = lambda s: pc(c["primary"]["events"] + min(A, b["absent_studies_held"] / s), c["primary"]["n"])
h = J("chasing")
control = b["positive_control"]["found"] / b["positive_control"]["n"]

open("papers/04-missed-studies.md", "w", encoding="utf-8").write(f"""# Studies in Cochrane reviews that PubMed and ClinicalTrials.gov do not hold: does a third free source find them?

DRAFT. Not peer reviewed. Matching and type readings not yet checked by a person.

## Abstract
**Background:** PubMed and ClinicalTrials.gov together held {ci(c['primary'])} of studies included in Cochrane
pairwise reviews, below a prespecified bar of 95%.
**Methods:** We searched Europe PMC and Crossref for every reference of the {A:,} studies held by neither. A source
closed the gap if the lower 95% confidence bound of combined coverage reached 95%.
**Results:** Europe PMC held {e['absent_studies_held']} of the missing studies and Crossref {x['absent_studies_held']}.
Coverage became {ci(e['coverage'])} with Europe PMC, {ci(x['coverage'])} with Crossref, and {ci(b['coverage'])} with
both.
**Conclusions:** Neither source, alone or together, closed the gap.

## Introduction
Restricting searches to PubMed has changed some review results in simulation [1], and registry searches have found
additional trials [2]. We asked what the two sources miss and whether another free source would supply it.

## Methods
The protocol was published before any lookup. A source held a study if it returned a record with the same normalised
title and a year within 1, or, for Crossref, if the reference's DOI resolved. A positive control of
{b['positive_control']['n']} references with PubMed IDs tested the title search without DOIs. Citation types were
assigned by fixed text rules. Intervals resample reviews.

## Results
| Source | Coverage with PubMed and ClinicalTrials.gov | Positive control found |
|---|---|---|
| Europe PMC | {ci(e['coverage'])} | {e['positive_control']['found']} of {e['positive_control']['n']} |
| Crossref | {ci(x['coverage'])} | {x['positive_control']['found']} of {x['positive_control']['n']} |
| Both | {ci(b['coverage'])} | {b['positive_control']['found']} of {b['positive_control']['n']} |

| Type of missing study (by rule) | Studies | In Europe PMC | In Crossref |
|---|---|---|---|
{table}

In {size['reviews']} reviews with both kinds of study, the median size of missing studies was
{size['median_ratio_absent_to_present']:.2f} times that of present studies (95% CI {size['ci95'][0]:.2f} to
{size['ci95'][1]:.2f}).

**Check of the type rules.** An AI reader agreed with the rule in {t['agree']} of {t['judgeable']} judgeable items of
{t['sampled']} sampled. One fault: "suppl" also matched words such as "supplements". Correcting it after the analysis
changes conference abstracts from {t['conference_abstracts_as_frozen']} to {t['conference_abstracts_with_fault_fixed']}.
The table shows the rules as frozen. Trial registry records were also often classed as reports or abstracts.

**Allowance for search misses (post hoc, rough).** The two title searches together found {pc(control, 1)} of the
control references. Dividing the number of missing studies found by that share gives coverage of about
{allowance(control)}, still below 95%.

**Follow-up: one round of citation chasing (post hoc, own published protocol).** Seeds were every study PubMed
holds, so this is the best case for a narrow search. Reference lists and citing articles found
{ci(h['missing_found'])} of the missing studies. Coverage became {ci(h['coverage'])}, short of the 95% bar. In a
positive control, the same method found {ci(h['positive_control'])} of PubMed-held studies. It returned a median of
{h['records_per_review']['median']:,.0f} records per review (an upper estimate, because one record can be counted twice).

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
""")
