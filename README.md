# Bioartificial pancreas research

**Research decision.** Test whether an instrument can distinguish loss of transport from a misleading readout before proposing an implant. Living cell devices already exist. The reviewed evidence does not demonstrate a durable cure for type 2 diabetes or establish the novelty of this concept.

[Searchable notebook](reports/Research.html) · [Type 2 brief (PDF)](reports/Type-2-brief.pdf) · [Evidence index](research/index.csv) · [Queries](research/queries.csv)

Download the HTML file and open it locally to filter 295 source records. GitHub's source viewer does not execute the filter.

| Question | Research |
|---|---|
| Where could replacement add value? | [Type 2 review](research/type2.md) and [terminology](research/family.md) |
| What has worked in humans? | [Evidence map](research/evidence.md) |
| What do failed trials and real glucose traces show? | [Translation](research/translation.md) and [delay analysis](research/delay.csv) |
| What should be measured? | [Design and risks](research/engineering.md) and [diffusion model](research/results.md) |
| How can this be checked and extended? | [Methods and recovery record](research/search.md) and [90-day program](research/plan.md) |

Reconstructed on 25 December 2026 from the prior notebook and repeated searches. Counts describe records retrieved, not full texts reviewed. No medical advice, dosing algorithms or human-use designs. Run `python3 -m unittest discover -s tools -v` from this directory. See the methods for reproducing the full analysis.

## New engineering work

[Read the instrument simulations](research/experiment.md). Swapping sensors cancels stable response mismatch under the model. A matched blank can remove a shared delay. Neither distinguishes a delay that appears only when the sample is installed. The flow study supplies an explicit counterexample and motivates moving measurement points to the insert boundaries.

| Study | Output |
|---|---|
| Same-timestamp glucose replay | [Matched results](research/matched.csv) |
| Single vs paired vs swapped sensors | [Summary](research/fixture-summary.csv) · [1,600 simulated challenges](research/fixture-runs.csv) |
| Blank correction and balanced swaps | [Summary](research/control-summary.csv) · [3,200 simulated challenges](research/control-runs.csv) |
| Sensitivity to the assumed flow law | [1,000 resamples per case](research/flow-summary.csv) |

Run the simulations with Python 3.12 and its standard library. The flow calculation reads control-runs.csv from the previous step. For the separate matched glucose replay, install the dependencies described in the methods and add `--matched` to the cgm.py command.

```sh
python3 tools/bench.py ../reproduction
python3 tools/controls.py ../reproduction
python3 tools/flow.py ../reproduction
```
