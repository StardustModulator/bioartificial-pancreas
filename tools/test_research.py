import unittest
import csv
from pathlib import Path
from model import compare, wilson
from cgm import compare_delay
from review import query, QUERIES

ROOT = Path(__file__).resolve().parents[1]


class Calculations(unittest.TestCase):
    def test_geometry(self):
        self.assertEqual(compare(.5, 2), (2, .25, 2, .25))
        self.assertEqual(compare(2, 0, 2, 2), (.5, 4, 0, 2))

    def test_crossover(self):
        self.assertEqual(sum(compare(.5, 1.75)[1:3]), sum(compare(1, .5)[1:3]))

    def test_interval(self):
        a, b = wilson(10, 12)
        self.assertAlmostEqual(a, .552, places=3)
        self.assertAlmostEqual(b, .953, places=3)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            compare(0, 1)


class Retrieval(unittest.TestCase):
    def test_papers(self):
        def get(url):
            first = 'cursorMark' not in url
            return {"hitCount": 2, "nextCursorMark": "next" if first else None,
                    "resultList": {"result": [{"id": 1 if first else 2}]}}
        self.assertEqual(query('devices',get)['rows'],[{'id':1},{'id':2}])

    def test_registry(self):
        def get(url):
            if "pageToken" in url:
                return {"studies": [{"id": 2}], "totalCount": 2}
            return {"studies": [{"id": 1}], "nextPageToken": "a", "totalCount": 2}
        self.assertEqual(len(query({},get)['rows']),2)

    def test_incomplete(self):
        with self.assertRaises(ValueError):
            query({},lambda _: {"totalCount": 2, "studies": [{}]})

    def test_loop(self):
        with self.assertRaisesRegex(ValueError,'Repeated cursor'):
            query({},lambda _: {"studies": [{}], "nextPageToken": "same", "totalCount": 3})

    def test_catalog(self):
        with (ROOT/'research/index.csv').open() as f:
            rows=list(csv.DictReader(f))
        ids = {r['record'] for r in rows}
        self.assertEqual(len(rows),len(ids))
        self.assertTrue({'MED/38684699','NCT07118475','NCT04678557'} <= ids)
        with (ROOT/'research/queries.csv').open() as f:
            counts={q['search']:int(q['hits']) for q in csv.DictReader(f)}
        self.assertEqual(set(counts),set(QUERIES))
        for key,count in counts.items():
            self.assertEqual(count,sum(key in r['searches'].split() for r in rows))


class SensorDelay(unittest.TestCase):
    def test_boundary_and_recovery(self):
        r = compare_delay([0, 300, 600, 900], [180, 181, 181, 179], 1)
        self.assertEqual((r["missed_high"], r["stale_high"]), (1, 1))
        self.assertEqual(r["discordant_pct"], 66.67)
        self.assertEqual(r["mae"], 1.0)

    def test_no_gap_bridging(self):
        r = compare_delay([0, 300, 1200, 1500, 1800], [50, 400, 150, 150, 150], 2)
        self.assertEqual((r["pairs"], r["mae"]), (1, 0))
        with self.assertRaises(ValueError):
            compare_delay([0, 900], [80, 220], 1)
