# Can an instrument tell where a delay came from?

**Engineering decision • 25 December 2026**
Build the first cell-free prototype as a measurement instrument with a reference channel, reversible readouts and an interchangeable blank. Report changes in **total transport delay**. The simulations below show why attributing a delay to a membrane alone is premature. No physical prototype or implant has been tested.

## Why timing matters

The original replay compared lags using slightly different timestamps. A second pass now requires a contiguous 30-minute history for every lag. Disagreement with the latest sensor rises with lag in all five traces even when comparison times are identical.

| Trace | Common timestamps | 5 min | 15 min | 30 min |
|---|---:|---:|---:|---:|
| 1 | 2,299 | 0.87% | 2.57% | 4.74% |
| 2 | 2,784 | 2.01% | 4.63% | 7.76% |
| 3 | 1,382 | 1.81% | 4.12% | 7.38% |
| 4 | 3,563 | 1.04% | 2.50% | 4.35% |
| 5 | 2,827 | 2.48% | 6.97% | 13.26% |

These figures describe artificially delayed sensor readings. They supply no estimate of delay in a physiological system. The next simulations are separate, using arbitrary time steps and synthetic inert tracer pulses.

## Experiment 1 · Swap the readouts

Imagine a tracer pulse splitting into a test path and a reference bypass. Read the test with sensor A and bypass with B, then reverse the readouts without moving the tubing. Define the pulse centroid as the signal-weighted mean sample index. With linear, time-invariant components, conserved pulse shapes up to gain and a complete observation window, centroids of convolved responses add.

If path difference is P and relative sensor delay is S, the first difference is P + S and the reverse is P − S. Averaging cancels a stable S. Subtract the corresponding baseline to estimate the change. A shared inlet delay cancels within each orientation. This is a standard measurement principle. No priority claim is made.

Each simulated component is a first-order filter with update fraction 1/(1 + delay). A unit pulse spans 12 of 180 samples. The 200 simulated fixtures use independent uniform baseline delays for common input [1,5], test [3,7], reference [1,3], A [6,9] and B [1,5]. Add independent Gaussian readout noise with standard deviation 0.0015. One baseline per fixture is shared across challenges. A flag means estimated increase ≥2 sample intervals. This is an illustrative threshold.

| Injected change | Single readout flags | Paired flags | Swap average flags |
|---|---:|---:|---:|
| No change | 0 | 0 | 0 |
| Shared input +4 | 200 | 0 | 0 |
| Sensor A +4 | 200 | 200 | 0 |
| Material +4 | 200 | 200 | 200 |
| Material +4, sensor A −4 | 0 | 0 | 200 |
| Test plumbing +4 | 200 | 200 | 200 |
| A changes by −5 only after swap | 0 | 0 | 199 |
| Material +1 | 0 | 0 | 0 |

**Interpretation.** The swap found a change masked by equal and opposite sensor drift. It failed almost every time A changed between orientations. No algorithm based solely on the path difference can distinguish equal additive delays from two components of that path. The swapped method also uses more observations. Compare equal acquisition time in physical testing.

## Experiment 2 · Repeat in reverse order with a blank

Simulate orientations A–B–B–A, where each letter names the test sensor. This makes the signs of sensor mismatch +, −, −, +. Their sum and first moment vanish, canceling constant and linear drift within a block in the ideal model. Repeat with an empty insert in the same test path. Subtract blank from sample, then compare with baseline. The simulation assumes identical plumbing and repeatable drift across insert blocks except where explicitly challenged.

| 200 fixtures per case | Balanced flags | After blank | After blank at 3× noise |
|---|---:|---:|---:|
| No change | 0 | 0 | 0 |
| Material +4 | 200 | 200 | 200 |
| Plumbing shared by test and blank +4 | 200 | 0 | 2 |
| A drifts +1.5 each step | 0 | 0 | 0 |
| A steps +5 halfway through | 0 | 0 | 1 |
| Material +4, plumbing +4 and linear drift | 200 | 200 | 200 |
| Plumbing +4 only with sample installed | 200 | 200 | 200 |
| Material exactly at +2 threshold | 107 | 106 | 106 |

A separate consistency check compared first and last orientation pairs. It marked a measurement indeterminate if any pair-average difference exceeded 1.5. This rejected 145/200 combined cases at nominal noise even though all flagged before rejection. It rejected zero sample-only plumbing cases at nominal noise. **Do not adopt that check as a safety gate.** It penalizes linear drift the balanced estimator already removes, yet misses stable bias. All counts above precede rejection. The raw files retain every run.

## Experiment 3 · Can several flow rates resolve the ambiguity?

For a fixed additional volume, residence time scales as volume divided by flow. Suppose the change at normalized flow Q follows y(Q) = M + V/Q. M represents flow-independent delay. Fit the endpoints Q = 0.5 and 2 and hold out Q = 1. The fitted intercept is (4 times the fast-flow delay minus the slow-flow delay) divided by 3. The middle prediction is one third of the slow measurement plus two thirds of the fast measurement.

For sensitivity analysis, resample independent errors from the 200 unchanged, nominal-noise, blank-corrected runs. There are 1,000 synthetic draws per scenario. The intervals are empirical percentiles of simulated estimates, never clinical confidence intervals.

| Scenario | Actual material change at Q = 1 | Fitted intercept without noise | 5th–95th percentile | Flags / 1,000 |
|---|---:|---:|---:|---:|
| Constant material +4 | 4 | 4 | 3.54–4.48 | 1,000 |
| Extra plumbing 4/Q | 0 | 0 | −0.47–0.47 | 0 |
| Both | 4 | 4 | 3.58–4.48 | 1,000 |
| Plumbing follows 4/Q^0.3 | 0 | 2.69 | 2.23–3.18 | 992 |
| Material follows 0.8 + 3.2/Q | 4 | 0.8 | 0.34–1.32 | 0 |

**The important counterexample.** A material response of 0.8 + 3.2/Q has exactly the same response at every flow as a constant material term of 0.8 plus a plumbing term of 3.2/Q. The middle residual is zero without noise. Collecting more flow points alone cannot separate the two. In the weak flow-scaling example only 2/1,000 middle residuals exceeded one unit, despite 992 false material flags. A good fit is insufficient evidence of cause.

## Physical validation decision

Move the measurement boundaries closer to the passive insert. Put independent upstream and downstream optical measurement points immediately at its interfaces and log a separate flow meter. Preserve a reference bypass and a geometry-matched blank. Any trapped volume inside the measurement boundaries remains indistinguishable from the insert without additional evidence.

1. Start with a transparent inert loop, water and a suitable nonhazardous optical tracer. Use no biological material. Record input, output, actual flow, instrument IDs, switching times, temperature, sample identity and unsmoothed traces.
2. With coded fixtures, independently vary external tubing volume, internal blank volume and a passive delay element. Include swaps, interrupted signals and recovery tails. Randomize order. Test whether swapping sensors itself changes the fluid path.
3. Measure baseline variation on separate days and assemblies before setting acceptance limits. Reject invalid traces for clipping, missing timestamps, bubbles or incomplete pulse recovery based on independently calibrated checks. Log all exclusions.
4. Freeze the estimators and limits before testing held-out assemblies. Compare equal-duration single, paired, swapped and localized configurations. Report test–retest spread, timing error, flag counts, invalid fraction, area recovery and failures per assembly. Count assemblies, not individual samples, as replicates.
5. Continue only if the localized estimator resolves a known insert change beyond calibrated uncertainty when tubing changes independently. Otherwise retain total delay as the only justified output. No membrane, oxygenation, immune or therapeutic claim follows from this bench test.

Limitations include linear filters, finite windows, independent noise, a shared baseline, ideal switches and an arbitrary threshold. The flow experiment assumes identically distributed delays in the error resampling. It tests sensitivity to model structure. Biological uptake, blood flow, secretion, fibrosis, fouling and sensor calibration in tissue are outside these simulations.
