"""Second simulation. A blank in the same test path and balanced sensor order."""
import csv
from pathlib import Path
from random import Random
import sys

from bench import Fixture, LIMIT, RUNS, SEED, centroid, lag, save

# material change, shared plumbing change, linear drift per step,
# sensor step at midpoint, sample-only plumbing change
CASES = {
    "unchanged": (0,0,0,0,0),
    "material": (4,0,0,0,0),
    "plumbing": (0,4,0,0,0),
    "linear_drift": (0,0,1.5,0,0),
    "step_drift": (0,0,0,5,0),
    "combined": (4,4,1.5,0,0),
    "sample_only_plumbing": (0,0,0,0,4),
    "near_threshold": (2,0,0,0,0),
}
CLOSURE = 1.5


def block(fixture, material, tube, slope, jump, rng, noise):
    inlet = lag([1.0]*12+[0.0]*168, fixture.common)
    test = lag(lag(inlet,material),tube)
    ref = lag(inlet,fixture.bypass)

    def read(channel, delay):
        return centroid([v+rng.gauss(0,noise) for v in lag(channel,delay)])

    differences = []
    for t,sign in enumerate((1,-1,-1,1)):
        a = fixture.a + slope*t + (jump if t >= 2 else 0)
        st, sr = (a,fixture.b) if sign == 1 else (fixture.b,a)
        differences.append(read(test,st)-read(ref,sr))
    return differences


def estimate(values):
    a,b,c,d = values
    return sum(values)/4, abs((a+b)-(c+d))/2


def measure(f, case, rng, noise):
    change, tube, slope, jump, extra = case
    sample = block(f, f.material+change, tube+extra, slope, jump, rng, noise)
    blank = block(f, 0, tube, slope, jump, rng, noise)
    s, cs = estimate(sample)
    b, cb = estimate(blank)
    return s, s-b, max(cs,cb)


def run(noise, runs=RUNS):
    rng = Random(SEED+1)
    for i in range(runs):
        f = Fixture(rng.uniform(1,5),rng.uniform(3,7),rng.uniform(1,3),
                    rng.uniform(6,9),rng.uniform(1,5))
        pre = measure(f, CASES['unchanged'], rng, noise)
        for name, case in CASES.items():
            post = measure(f, case, rng, noise)
            yield dict(noise=noise, fixture=i, scenario=name, truth=case[0],
                       balanced=post[0]-pre[0], corrected=post[1]-pre[1],
                       closure=max(pre[2],post[2]))


def summarize(rows):
    for noise in sorted({r['noise'] for r in rows}):
        for case, params in CASES.items():
            group = [r for r in rows if r['noise']==noise and r['scenario']==case]
            valid = [r for r in group if r['closure'] <= CLOSURE]
            yield dict(noise=noise,scenario=case,truth=params[0],fixtures=len(group),
                       balanced_flags=sum(r['balanced']>=LIMIT for r in group),
                       corrected_flags=sum(r['corrected']>=LIMIT for r in group),
                       corrected_mae=round(sum(abs(r['corrected']-params[0]) for r in group)/len(group),3),
                       indeterminate=len(group)-len(valid),
                       accepted_flags=sum(r['corrected']>=LIMIT for r in valid))


if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True)
    rows = [r for noise in (.0015,.0045) for r in run(noise)]
    save(out/'control-runs.csv',rows)
    save(out/'control-summary.csv',list(summarize(rows)))
