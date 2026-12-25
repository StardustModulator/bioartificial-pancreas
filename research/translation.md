# What the device results imply

## Count failures alongside surviving cells

[βAir](https://pubmed.ncbi.nlm.nih.gov/29288549/) sustained cells in four adults for three to six months. A refillable oxygen supply coexisted with minute circulating C-peptide, no measurable metabolic improvement, fibrosis, amyloid and a blunted response in retrieved devices. Oxygen deserves measurement alongside transfer and function.

Both [VC-01 studies](https://clinicaltrials.gov/study/NCT02239354?tab=results) list insufficient functional engraftment as the termination reason. In the [second study](https://clinicaltrials.gov/study/NCT04678557?tab=results), 31 enrolled. Only one person in cohort 2 had a calculable change in stimulated C-peptide area under the curve. Cohort 1's evaluable sentinel devices showed viable cells relative to animal model expectations as follows.

| Week | People | Test units | Percent of animal expectation |
|---:|---:|---:|---:|
| 4 | 10 | 45 | 18.27 |
| 8 | 5 | 8 | 6.23 |
| 12 | 11 | 23 | 7.58 |
| 26 | 3 | 5 | 8.02 |

The percentages measure a ratio to an animal benchmark. They cannot estimate the surviving fraction of the original human graft. Very low-survival units were excluded. The changing sample prevents fitting a reliable decay curve. Retain failed and unavailable samples in future accounting.

[VC-02](https://pubmed.ncbi.nlm.nih.gov/35028608/) allowed vessel ingrowth. Investigators found engraftment and insulin expression in 63% of explanted units and circulating C-peptide in 6/17 people. Surgical and drug-related adverse events occurred. A [later report](https://pubmed.ncbi.nlm.nih.gov/38012450/) found 3/10 reached stimulated C-peptide ≥0.1 nmol/L from month six. The strongest responder moved from 55% to 85% time in range at month 12. Neither device counts nor the best individual response give the success rate per person. [VX-264](https://clinicaltrials.gov/study/NCT05791201) listed seven enrolled, active but not recruiting and no posted results. Avoid assigning an unreported failure mechanism.

## Translational signals

- [Pham, 2025](https://pubmed.ncbi.nlm.nih.gov/40789835/) reported reversal of diabetes for up to three months in rats with an oxygen-generating chamber. Human durability and maintenance remain open.
- [Photiadis, 2025](https://pubmed.ncbi.nlm.nih.gov/39557121/) studied a vascular device in three nondiabetic swine for 30 days. Recovery of functional tissue does not establish disease control or long-term patency.
- [Emerson, 2024](https://pubmed.ncbi.nlm.nih.gov/38488241/) demonstrated spatial MRI-based oxygen measurement in vitro. A high oxygen reading can also reflect reduced consumption after cell loss.
- [Hara, 2026](https://pubmed.ncbi.nlm.nih.gov/43081837/) reported poorer graft performance in mice involving human islet amyloid polypeptide. The βAir findings support measuring intrinsic cell stress but cannot establish causality.
- [de Jongh, 2024](https://pubmed.ncbi.nlm.nih.gov/39328250/) interviewed 24 people with type 1 diabetes. Burden, risk, location, follow-up and access mattered. Repeat this assessment in the intended population.

## Real glucose data and simulated readout delay

The [iglu study description](https://github.com/cran/iglu/blob/cfadbeff406fc7603c84ca3ba8dec85c8f6de177/man/example_data_5_subject.Rd) describes five non-insulin users with type 2 diabetes selected for elevated oxygen desaturation during sleep. We used 13,866 public Dexcom G4 readings. No participant was wearing a cell implant.

How often does a stale reading disagree with the latest reading about whether glucose exceeds 180 mg/dL? The current sensor is a comparison signal, not a blood reference. This analysis tests display timing only.

| Trace | Readings | Mean mg/dL | Readings 70–180 | 5 min disagreement | 15 min | 30 min |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 2,915 | 123.7 | 91.66% | 0.99% | 2.76% | 4.74% |
| 2 | 2,829 | 218.5 | 26.44% | 2.06% | 4.78% | 7.76% |
| 3 | 1,533 | 154.0 | 81.34% | 2.00% | 4.15% | 7.38% |
| 4 | 3,664 | 129.7 | 95.11% | 1.04% | 2.49% | 4.35% |
| 5 | 2,925 | 174.6 | 62.12% | 2.58% | 7.23% | 13.26% |

Trace 2 had the highest mean. Trace 5 had the greatest timing sensitivity. At 15 minutes it missed 104 high readings and remained high for 104 readings already back to 180 or below. Total counts were exactly right yet 208/2,875 timestamps disagreed. Report misses and stale highs separately. These are correlated readings, not independent clinical events.

The source had no duplicate within-person timestamps or missing row values. One gap exceeded 160 hours. We required every intervening interval to be 270–330 seconds and never filled gaps. Each lag therefore uses a slightly different sample. Range fractions use observed readings. Low readings were too sparse for safety inference. Sensor delay, tissue transport, secretion and insulin action must remain separate. No dosing decisions follow from this analysis.
