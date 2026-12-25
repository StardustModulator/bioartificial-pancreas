# Review scope and reproducibility

The 24 December 2026 notebook was reconstructed on 25 December. The previous workspace, two unpushed commits (0dfa173, dad7cd0) and original binary artifacts were unavailable. The report is a reconstruction from retained notes, API searches and calculations. It does not preserve the old Git history. No patient files are included.

The 22 targeted Europe PMC and ClinicalTrials.gov searches include known-ID lookups, citation tracing from the Shanghai report and comparator studies. Both runs yielded 240 literature hits (220 distinct records) and 91 registry hits (75 distinct trials). Equal totals cannot prove identical membership. See queries.csv for exact UTC retrieval times and URLs and index.csv for titles, source IDs and query memberships. Results may change. Date filters on selected searches preserve the original review window.

Deduplication uses source plus ID for papers and NCT number for trials. Multiple papers may describe the same cohort. Hits include commentary, preprints, irrelevant records and trials mentioning populations only to exclude them. Retrieval is distinct from full-text review. The original review prioritized the full Wu report, Scholz critique, selected ADA and Tian sections, FDA notice, clinical abstracts and registry results. Other linked papers include background leads. A subscription-only follow-up was identified from metadata.

This is a targeted single-reviewer synthesis. No exhaustive global search, independent double screening, pooled estimate, patent clearance or formal bias assessment was completed. Portability of trial status, care access, eligibility and approvals is limited.

## Reproduce

From the project root, use Python 3.10+ and a fresh snapshot folder. Interrupted runs can resume. The catalog rejects incomplete counts and duplicate identifiers within a query.

```sh
python3 tools/review.py ../snapshot
python3 tools/catalog.py ../snapshot ../index
python3 tools/model.py
python3 -m unittest discover -s tools -v
```

The following optional steps require the Python packages in requirements.txt. Reports also require Pandoc 3 and the system libraries for WeasyPrint. The glucose reader verifies the source SHA-256 before parsing. Raw data and responses stay outside the checkout.

```sh
python3 tools/cgm.py > ../check.csv
diff research/delay.csv ../check.csv
python3 tools/report.py ../reader
```

## Systematic extension

Search MEDLINE, Embase, CENTRAL, WHO ICTRP, Chinese registries, CTIS and regulators from inception. Include adverse and discontinuation terms, electronic alternatives, economics and patient preferences in separate queries. Document languages, translations, corrections, missing text and forward/backward citation searches.

Pair independent reviewers. Log inclusion decisions and exclusion reasons. Group by cohort, device generation, baseline risk, diabetes type, prior organ graft, site, cell source and immune regimen. Extract baseline secretion and resistance, medications, weight, comparator, funding, prespecified outcome, follow-up, denominator, deaths, missing data and all repeat procedures. Match protocols to outcomes. Evaluate randomized evidence with RoB 2, observational comparisons with ROBINS-I, case reports with JBI tools and certainty by outcome. Avoid pooling incompatible interventions or endpoint definitions.
