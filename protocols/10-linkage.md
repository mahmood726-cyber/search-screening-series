# Study 10: can registrations and publications be linked? (frozen v1, 2026-12-24)

**Unit:** pair of (NCT number, PubMed ID) both given for one study in a review's references.
**Outcome:** the pair is recovered by (a) the PubMed record's databank or abstract NCT number, (b) the snapshot's
study_references table, (c) either.
**Criterion:** automated linkage is called adequate only if the lower 95% bound for (c) is at least 90%.
**Limit:** reviews cite registrations mostly for recent trials; results apply to those.
