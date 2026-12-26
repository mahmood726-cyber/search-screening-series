# Study 12a: does one round of citation chasing find what PubMed and ClinicalTrials.gov miss? (frozen v1, 2026-12-26)

**Status of this design:** post hoc. It was chosen after studies 2 and 4 failed their criteria, and uses the same
reviews. Passing would be a lead to test on unseen reviews (study 12), not proof. It does not change study 12's
thresholds. Before freezing, the citation services were called on two papers to see their format; no missing study
had been looked up in any of them.

**Seeds:** every study of a review that PubMed holds (as in study 2), by its PubMed ID(s). This assumes a narrow search
retrieves all of them, so the results are the best case for that search.

**Chasing, one round:** reference lists of each seed (Europe PMC; Crossref where deposited) and articles citing each
seed (OpenCitations). No second round, and nothing is chased from records found.

**Target:** every study held by neither PubMed nor ClinicalTrials.gov (study 2's "absent").

**Found:** a reference-list entry has the same DOI as a target reference, or contains its normalised title (at least 20
characters) with a year within 1 where a year is given; or a citing article has the target's DOI. Target DOIs come from
the citation text or a Crossref title search.

**Primary outcome:** share of resolved studies that are in PubMed or ClinicalTrials.gov or found by chasing.
**Criterion:** sufficient only if the lower 95% bound (review-cluster bootstrap, seed 20261227) is at least 95%.

**Secondary:** share of missing studies found; backward and forward separately; by citation type (study 4 rules, with the
"supplement" fault fixed); number of distinct records per review that chasing returns for screening; and a positive
control: the share of PubMed-held studies found by chasing from the review's other PubMed-held studies.

**Limits:** citation data are incomplete, forward matching needs a DOI, registry-only studies are not used as seeds,
and finding a record is not the same as a reviewer including it.
