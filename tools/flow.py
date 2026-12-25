"""Test a flow-scaling assumption on synthetic delays, using centroid noise
sampled from controls.py. Normalized rates and arbitrary times only."""
import csv
from pathlib import Path
from random import Random
import sys
from bench import LIMIT, SEED, save

# material delay at reference flow, plumbing delay, plumbing exponent,
# fraction of material delay that also follows inverse flow
CASES = {
    'material': (4,0,1,0),
    'plumbing': (0,4,1,0),
    'both': (4,4,1,0),
    'weak_flow_scaling': (0,4,.3,0),
    'flow_sensitive_material': (4,0,1,.8),
}
RATES = (0.5, 1, 2)


def response(case, rate):
    m, p, exponent, fraction = case
    return m*(1-fraction+fraction/rate)+p/rate**exponent


def fit(delays):
    # y = intercept + slope / rate. Endpoints fit, middle held out.
    slow, mid, fast = delays
    slope = (slow-fast)/1.5
    return fast-.5*slope, mid-(fast+.5*slope)


def simulate(errors, draws=1000):
    rng = Random(SEED+2)
    for name, case in CASES.items():
        clean = [response(case,q) for q in RATES]
        exact, residual = fit(clean)
        trials = [fit([d+rng.choice(errors) for d in clean]) for _ in range(draws)]
        estimates = sorted(r[0] for r in trials)
        yield dict(scenario=name, truth=case[0], reference_delay=clean[1],
                   noiseless_intercept=round(exact,3), mid_residual=round(residual,3),
                   draws=draws, flags=sum(v>=LIMIT for v in estimates),
                   p05=round(estimates[int(draws*.05)],3),
                   p95=round(estimates[int(draws*.95)-1],3),
                   large_residual=sum(abs(r)>1 for _,r in trials))


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    with (folder/'control-runs.csv').open() as f:
        errors = [float(r['corrected']) for r in csv.DictReader(f)
                  if r['scenario']=='unchanged' and float(r['noise'])==.0015]
    save(folder/'flow-summary.csv',list(simulate(errors)))
