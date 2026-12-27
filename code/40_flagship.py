"""Merged manuscript (studies 2, 3, 4, 12a). Result numbers and the figure come from results/*.json."""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

J = lambda n: json.load(open(f"results/{n}.json", encoding="utf-8"))
c, k, m, h, a, mt, f, tc, ty = (J(n) for n in ("coverage", "conclusions", "missed", "chasing", "absent_check",
                                               "matching", "fuzzy_check", "title_search_control", "missed_type_check"))
pc = lambda d: f"{100 * d['events'] / d['n']:.1f}%"
ci = lambda d: f"{pc(d)} (95% CI {100 * d['ci95'][0]:.1f} to {100 * d['ci95'][1]:.1f})"
nn = lambda d: f"{d['events']:,}/{d['n']:,}"
P = c["primary"]
A = m["absent_studies"]
e = k["eligibility"]
union_max = (P["events"] + min(A, m["both"]["absent_studies_held"] + h["missing_found"]["events"])) / P["n"]

# Figure 1: one series, one hue, direct labels; the 95% bar as a reference line
rows = [("PubMed alone", c["pubmed_alone"]), ("PubMed + ClinicalTrials.gov", P),
        ("... + citation chasing", h["coverage"]), ("... + Europe PMC and Crossref", m["both"]["coverage"])]
fig, ax = plt.subplots(figsize=(8, 3.2), dpi=200)
for i, (name, d) in enumerate(rows):
    y, x = len(rows) - 1 - i, 100 * d["events"] / d["n"]
    ax.plot([100 * v for v in d["ci95"]], [y, y], color="#2a78d6", lw=2)
    ax.plot(x, y, "o", color="#2a78d6", ms=8)
    ax.annotate(f"{x:.1f}%", (x, y), (0, 8), textcoords="offset points", ha="center", fontsize=8, color="#222")
ax.axvline(95, color="#666", ls="--", lw=1)
ax.annotate("prespecified bar (lower limit)", (95, 3.45), (4, 0), textcoords="offset points", fontsize=8, color="#444")
ax.set_yticks(range(len(rows)), [r[0] for r in rows][::-1], fontsize=8.5)
ax.set_xlim(82, 100)
ax.set_ylim(-0.5, 3.8)
ax.set_xlabel("Included studies held or found, % of resolved studies (95% CI)", fontsize=8.5)
ax.tick_params(axis="x", labelsize=8)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.grid(axis="x", color="#e5e5e5", lw=0.6)
ax.set_axisbelow(True)
fig.tight_layout()
fig.savefig("papers/figures/coverage.png")

names = ["journal article", "conference abstract", "thesis or dissertation", "report, book or web page",
         "other trial registry", "unpublished or personal", "other"]
types = "\n".join(f"| {n} | {m['types'][n]['studies']:,} | {m['types'][n]['crossref']} |" for n in names)
sens = [("Primary", k["primary"]), ("First-listed analysis of each review", k["first_analysis_only"]),
        ("Fixed effect", k["fixed_effect"]), ("Wald interval", k["wald"]), ("Cardiovascular reviews", k["cardiology"]),
        ("Unresolved studies counted present", k["unresolved_counted_present"]),
        ("Unresolved studies counted absent", k["unresolved_counted_absent"]),
        ("Analyses that lost a study", k["analyses_that_lost_a_study"])]
sens = "\n".join(f"| {n} | {ci(d)} | {nn(d)} |" for n, d in sens)

text = f"""# How much of the evidence in Cochrane reviews do free sources hold? A meta-research study with prespecified thresholds

DRAFT. Not peer reviewed. No person has yet checked the study matching, the citation readings or this text.

## Abstract
**Background:** Systematic reviews search several databases, some by subscription. Searching only free sources could
save money and work if little were lost.

**Methods:** We took the studies included in Cochrane pairwise reviews and asked whether PubMed or ClinicalTrials.gov
held them, whether removing those held by neither changed meta-analysis results, and whether Europe PMC, Crossref or
one round of citation chasing supplied the rest. Coverage was to be sufficient only if the lower 95% confidence limit
reached 95%. Removal of studies was to be harmless only if the upper limit on materially changed meta-analyses was at
most 5%. Intervals are bootstrap intervals resampling reviews.

**Results:** Of {P['n']:,} resolved studies in {P['reviews']} reviews, PubMed or ClinicalTrials.gov held {ci(P)}.
Removing the others materially changed {ci(k['primary'])} of {k['primary']['n']:,} meta-analyses, and
{ci(k['analyses_that_lost_a_study'])} of those that lost a study. Coverage was {ci(m['both']['coverage'])} after adding
Europe PMC and Crossref, and {ci(h['coverage'])} after citation chasing.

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
Of {mt['study_labels']:,} study labels in {mt['reviews_with_references']} reviews, {P['n']:,} were resolved. PubMed
alone held {ci(c['pubmed_alone'])}. ClinicalTrials.gov added {ci(c['registry_increment'])}. Together they held {ci(P)}.
Without the registration-number amendment the figure was {ci(c['without_nct_label_rule'])}. Counting unresolved studies
as absent or present gave {pc(c['unresolved_counted_absent'])} to {pc(c['unresolved_counted_present'])}. In
cardiovascular reviews coverage was {ci(c['cardiology'])}.

![Coverage by combination of sources](figures/coverage.png)

**Figure 1.** Included studies held or found by each combination, with the 95% bar.

### What was missing
{A:,} studies were held by neither source. Europe PMC held {m['epmc']['absent_studies_held']} of them and Crossref
{m['crossref']['absent_studies_held']}.

| Type of missing study, by text rules | Studies | Held by Crossref |
|---|---|---|
{types}

An AI reader agreed with these rules in {ty['agree']} of {ty['judgeable']} judgeable items of {ty['sampled']} sampled.
The rules wrongly classed some articles with words such as "supplements" as conference abstracts; correcting this
changes that row from {ty['conference_abstracts_as_frozen']} to {ty['conference_abstracts_with_fault_fixed']}. In
{m['size']['reviews']} reviews with both kinds of study, missing studies had a median size
{m['size']['median_ratio_absent_to_present']:.2f} times that of held studies (95% CI
{m['size']['ci95'][0]:.2f} to {m['size']['ci95'][1]:.2f}).

### Citation chasing
Chasing found {ci(h['missing_found'])} of the missing studies: {pc(h['found_backward'])} in reference lists and
{pc(h['found_forward'])} among citing articles. The same method found {ci(h['positive_control'])} of PubMed-held
studies from their companions. It returned a median of {h['records_per_review']['median']:,.0f} records per review
(interquartile range {h['records_per_review']['quartiles'][0]:,.0f} to {h['records_per_review']['quartiles'][1]:,.0f};
an upper estimate, because a record can be counted twice). We did not test chasing and Crossref together. Even with no
overlap between what each found, their combined coverage could not exceed {100 * union_max:.1f}%.

### Effect on results
Of {e['analyses']:,} analyses, {e['measure_not_reproduced']:,} had no reproducible effect measure,
{e['duplicate_study']:,} listed a study twice and {e['under_two_studies']:,} had fewer than two usable studies, leaving
{k['poolable']:,}. Of these, {k['primary']['n']:,} had every study resolved.

| Analysis | Material change (95% CI) | Analyses |
|---|---|---|
{sens}

The estimate moved by more than half its original standard error in {ci(k['shift_over_half_se'])}.

## Discussion
PubMed and ClinicalTrials.gov held most included studies, and most meta-analyses kept their conclusion without the
rest. Neither finding met the standard we set in advance.

**The verdict on results depends on the threshold.** The point estimate of {pc(k['primary'])} was below our 5% limit;
the upper confidence limit was not. A 10% margin, as used in one earlier study [2], would have been met. The share
among analyses that lost a study, {pc(k['analyses_that_lost_a_study'])}, is the figure that matters when a reviewer
cannot know in advance which analyses will lose one.

**Comparison with earlier work.** Our finding that most results survive agrees with earlier studies [1,2]. Those studies
differ from ours in sources, review selection and definitions of change, so the figures are not directly comparable.

**Third sources.** Europe PMC added almost nothing to PubMed. Crossref held more, but it is a register of DOIs rather
than a screening database, so its figure overstates what a topic search would achieve. Citation chasing added little
and returned many records.

**Implications.** Reviewers who use only these sources should say so and should not assume that conclusions are
unaffected. The results do not show which subscription database would close the gap, and we did not test one.

### Limitations
- Matching of studies to references is unvalidated, and {mt['study_labels'] - P['n']:,} studies were unresolved. The
  effect of unresolved studies on results is large.
- Title searches miss records. In a positive control the PubMed title search recovered {tc['recovered']} of
  {tc['searchable']} known records. Checks added after the results found {a['studies_recovered']} of the absent studies
  by citation matching, and {f['likely_in_pubmed']} likely records in a looser search of {f['sampled']} of them.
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
"""
open("papers/flagship-free-sources.md", "w", encoding="utf-8").write(text)
print(len(text.split()), "words; combined upper bound", round(union_max, 4))
