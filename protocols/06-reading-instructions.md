# Study 6 procedure (2026-12-25, before any abstract was judged)

**Sample:** 600 pairs drawn at random (seed 20261224) from all (review, study, analysis name) combinations with numbers
and at least one matched PubMed abstract (code/06_sample.py). All matched reports' abstracts are shown together.
**Readers:** two AI readings of every item, made separately, by the same model. Neither sees the other's answers or
any study result. Then a person judges a random 100 (seed 20261225). Until then the result is an AI reading.

## Instructions given to each reader
For each item, decide what the abstract(s) report about the OUTCOME. Use only the abstract text, not background
knowledge. A closely matching measure or synonym counts (for example "death" for "mortality"). A different time point
of the same outcome counts.

- `N` a result for this outcome with numbers (counts, means, percentages, effect size or a p value)
- `D` a result stated in words only (for example "fewer infections", "no difference in pain")
- `M` the outcome is named (for example in methods) but no finding is given
- `A` the outcome is not mentioned
- `U` the outcome label is too unclear to judge

A general statement such as "no adverse events differed" counts as `D` for a specific adverse event.

## Analysis
Primary: share of judgeable pairs with no result (`M` or `A`), counting a pair only if both readers say no result.
Judgeable: neither reader answered `U`. Criterion (unchanged): lower 95% bound above 20%. Also reported: each reader
alone, share without numbers (`D`, `M`, `A`), and Cohen's kappa for result against no result. Intervals resample reviews.
