# Study 3: do conclusions change without the studies absent from both sources? (frozen v1, 2026-12-24)

**Unit:** pairwise analysis with at least 2 studies, all of them resolved (study 2 rules). Subgroups are combined;
a study appearing twice within an analysis makes the analysis ineligible.
**Effect measure:** the one (RR, OR, Peto OR, RD, MD, SMD, or generic inverse variance) that reproduces the
review's per-study estimates (relative error under 1%) for at least 90% of rows. Otherwise excluded and counted.
**Model:** random effects, REML; Hartung-Knapp interval with t on k-1 df and variance factor floored at 1;
ratios pooled on the log scale; 0.5 added only to studies with a zero cell. One study: its own Wald interval.
**Material change** after removing absent studies: no study left; or the interval starts or stops excluding no effect;
or the estimate changes side of no effect while either interval excludes it.
**Criterion:** removal is called harmless only if the upper 95% bound on the share of analyses with a material change
is at most 5%.
**Secondary:** share where the estimate moves by more than half the original standard error; first-listed analysis
of each review only; fixed-effect and Wald versions; share among analyses that actually lost a study.
**Sensitivity:** including analyses with unresolved studies, counting those as absent, then as present.
