"""Cell-free pulse simulation. Arbitrary time units. No biological parameters.

Run from project root: python3 tools/bench.py research
"""
from dataclasses import dataclass
from pathlib import Path
from random import Random
import csv
import math
import sys

SEED = 20261225
RUNS = 200
LIMIT = 2.0
METHODS = ('single', 'paired', 'swapped')
SCENARIOS = {
    # material delay, shared delay, sensor A drift, test-only plumbing delay,
    # additional drift of A between orientations
    'unchanged': (0, 0, 0, 0, 0),
    'shared': (0, 4, 0, 0, 0),
    'sensor': (0, 0, 4, 0, 0),
    'material': (4, 0, 0, 0, 0),
    'material_masked': (4, 0, -4, 0, 0),
    'plumbing': (0, 0, 0, 4, 0),
    'unstable_sensor': (0, 0, 0, 0, -5),
    'small_change': (1, 0, 0, 0, 0),
}


@dataclass(frozen=True)
class Fixture:
    common: float
    material: float
    bypass: float
    a: float
    b: float


def lag(signal, delay):
    """Causal filter whose normalized impulse centroid is delay samples."""
    if delay < 0:
        raise ValueError('Negative delay')
    a = 1 / (1 + delay)
    y = 0.0
    out = []
    for x in signal:
        y += a * (x-y)
        out.append(y)
    return out


def centroid(signal):
    area = math.fsum(signal)
    if not math.isfinite(area) or area <= 0:
        raise ValueError('Nonpositive or invalid recovered area')
    return math.fsum(i*x for i,x in enumerate(signal)) / area


def contrasts(test_a, ref_b, test_b, ref_a):
    first, second = test_a-ref_b, test_b-ref_a
    return test_a, first, (first+second)/2


def observe(fixture, fault, rng, noise=0.0015, samples=180):
    material, common, drift, tube, between = fault
    common_signal = lag([1.0]*12 + [0.0]*(samples-12), fixture.common+common)
    test = lag(lag(common_signal, fixture.material+material), tube)
    bypass = lag(common_signal, fixture.bypass)

    def measure(trace, delay):
        return centroid([v + rng.gauss(0,noise) for v in lag(trace, delay)])

    return contrasts(measure(test, fixture.a+drift), measure(bypass, fixture.b),
                     measure(test, fixture.b), measure(bypass, fixture.a+drift+between))


def run(runs=RUNS, seed=SEED):
    rng = Random(seed)
    for ident in range(runs):
        f = Fixture(rng.uniform(1,5),rng.uniform(3,7),rng.uniform(1,3),
                    rng.uniform(6,9),rng.uniform(1,5))
        baseline = observe(f, SCENARIOS['unchanged'], rng)
        for name,fault in SCENARIOS.items():
            change = [v-b for v,b in zip(observe(f,fault,rng),baseline)]
            yield dict(fixture=ident, scenario=name, truth=fault[0],
                       **dict(zip(METHODS,change)))


def summarize(rows):
    for name, fault in SCENARIOS.items():
        group = [r for r in rows if r['scenario'] == name]
        for method in METHODS:
            estimates = [row[method] for row in group]
            errors = sorted(abs(e-fault[0]) for e in estimates)
            n = len(group)
            yield dict(scenario=name, method=method, truth=fault[0], fixtures=n,
                       flags=sum(e >= LIMIT for e in estimates),
                       mean_estimate=round(math.fsum(estimates)/n, 3),
                       mean_abs_error=round(math.fsum(errors)/n, 3),
                       p95_abs_error=round(errors[math.ceil(.95*n)-1], 3))


def save(path, rows):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True)
    rows = list(run())
    save(out/'fixture-runs.csv', rows)
    save(out/'fixture-summary.csv', list(summarize(rows)))
