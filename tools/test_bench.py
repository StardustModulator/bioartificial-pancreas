import csv
from pathlib import Path
import unittest
from random import Random

import bench
import controls
import flow

DATA = Path(__file__).resolve().parents[1] / 'research'


class Instrument(unittest.TestCase):
    def test_centroid_additivity(self):
        x = [1.] * 12 + [0.] * 588
        y = bench.lag(bench.lag(x, 7), 3)
        self.assertAlmostEqual(bench.centroid(y)-bench.centroid(x),10)
        self.assertAlmostEqual(sum(y),sum(x))

    def test_invalid_trace(self):
        with self.assertRaises(ValueError):
            bench.centroid([0,0])
        with self.assertRaises(ValueError):
            bench.lag([1],-1)

    def test_sensor_swap(self):
        for s in (-7,0,9):
            self.assertEqual(bench.contrasts(4+s,0,4,s)[2],4)

    def test_linear_sensor_drift(self):
        self.assertEqual(controls.estimate([5,-2,-4,11])[0],2.5)

    def test_blank_and_hidden_volume(self):
        f = bench.Fixture(2,3,1,6,2)
        def read(name):
            return controls.measure(f,controls.CASES[name],Random(0),0)[1]
        self.assertAlmostEqual(read("plumbing"),read("unchanged"),places=5)
        self.assertAlmostEqual(read("material"),read("sample_only_plumbing"),places=5)

    def test_flow_intercept_and_ambiguity(self):
        for q in [.25,.5,1,2,3,5]:
            y = flow.response(flow.CASES['flow_sensitive_material'],q)
            self.assertAlmostEqual(y,.8+3.2/q)
        m,err = flow.fit([4+8/q for q in flow.RATES])
        self.assertAlmostEqual(m,4)
        self.assertAlmostEqual(err,0)

    def test_recompute_summaries(self):
        for name,mod,fields in [('fixture',bench,bench.METHODS),
                                ('control',controls,('noise','balanced','corrected','closure'))]:
            with (DATA/f'{name}-runs.csv').open() as f:
                rows=list(csv.DictReader(f))
            for row in rows:
                for k in fields:
                    row[k]=float(row[k])
            with (DATA/f'{name}-summary.csv').open() as f:
                expected=list(csv.DictReader(f))
            self.assertEqual([{k:str(v) for k,v in r.items()} for r in mod.summarize(rows)], expected)

    def test_matched_replay(self):
        with (DATA/'matched.csv').open() as f:
            rows=list(csv.DictReader(f))
        for i in range(5):
            group=rows[3*i:3*i+3]
            self.assertEqual(len({r['pairs'] for r in group}),1)
            rates=[float(r['discordant_pct']) for r in group]
            self.assertTrue(rates[0]<rates[1]<rates[2])
