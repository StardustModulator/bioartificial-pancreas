"""Reconstruct the 22 targeted searches. Raw responses stay outside Git."""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from time import sleep
from urllib.parse import urlencode
from urllib.request import urlopen

QUERIES = {
    "landmarks": '(EXT_ID:(34861146 OR 19549731 OR 21031332 OR 23043896 OR 22393012) AND SRC:MED) OR (AUTH:"Carlsson PO" AND TITLE:(transplant* OR "beta cells" OR "immune" OR "gene-edited") AND PUB_YEAR:2025) OR TITLE:"TRIMECO"',
    "immune": 'TITLE:("survival of transplanted" OR "without immunosuppression" OR "without immunosuppressive") AND TITLE:(diabetes OR islet*) AND FIRST_PDATE:[2025-01-01 TO 2026-12-24]',
    "classic": 'DOI:"10.1073/pnas.1317561110" OR DOI:"10.1038/nm.4030" OR DOI:"10.1038/nmat4290" OR DOI:"10.1016/j.cell.2014.09.040" OR DOI:"10.1038/nbt.3033" OR DOI:"10.2337/dci19-0028" OR TITLE:("TRIMECO" OR "microencapsulated human islets" OR "retrievable" AND "fiber" AND "islet")',
    "advanced": 'TITLE_ABS:("type 2" OR T2D OR T2DM) AND TITLE:("islet transplantation" OR "islet cell transplantation" OR "islet replacement" OR "stem cell-derived islets" OR "islet organoids") AND FIRST_PDATE:[2024-01-01 TO 2026-12-24]',
    "prototypes": {"query.term":"(macroencapsulation OR bioartificial pancreas OR encapsulated islets OR immunoisolation OR encapsulated pancreatic OR VC-01 OR VX-264) AND diabetes"},
    "citing": 'CITES:38684699_MED AND TITLE_ABS:("type 2" OR T2D OR T2DM)',
    "focused": 'TITLE_ABS:("type 2 diabetes" OR T2DM OR "type 2 diabetic" OR T2D) AND TITLE_ABS:("stem cell-derived islet" OR "stem cell-derived islets" OR "autologous islets" OR "bioartificial pancreas" OR "E-islets") AND FIRST_PDATE:[2024-01-01 TO 2026-12-24]',
    "cells": {"query.cond":"Diabetes Mellitus, Type 2","query.term":'("islet-like" OR "islet transplantation" OR "encapsulated islets" OR "islet tissue" OR "autologous islet" OR "islet organoids" OR "islet cells" OR "pancreatic progenitor")'},
    "benchmarks": 'EXT_ID:(38785209 OR 38411644 OR 34077499 OR 34462270 OR 27208344 OR 15983207 OR 10911004 OR 31618560 OR 35028608) AND SRC:MED',
    "gene": 'TITLE:("gene-edited" AND "islets") OR TITLE:("survival" AND "pancreatic islets" AND "immunosuppression") OR TITLE:("insulin" AND "pancreatic endoderm" AND "patients")',
    "case": 'TITLE:("type 2 diabetic patient" AND "islet") OR TITLE:("E-islet" OR "E-islets" OR "endoderm stem cell-derived") OR DOI:10.1038/s41421-024-00662-3',
    "proof": 'TITLE:("zimislecel" OR "stem cell-derived" OR "stem-cell-derived") AND (AUTH:Reichman OR AUTH:Wu) AND TITLE:(diabetes OR islets)',
    "type2": 'TITLE:("type 2" OR T2DM OR "type II") AND TITLE:("islet transplantation" OR "islet transplant" OR "islet cell transplantation" OR "regenerative islets" OR "stem cell-derived islets" OR "islet allotransplantation" OR "E-islets" OR "bioartificial pancreas")',
    "wx": 'TITLE_ABS:("E-islets" OR "endoderm stem cell-derived islets" OR "regenerative islet" OR "personalized endoderm") AND TITLE_ABS:diabetes',
    "devices": 'TITLE:("bioartificial pancreas" OR "bio-artificial pancreas" OR "encapsulated islets" OR "encapsulated human islets" OR "macroencapsulation" OR "islet encapsulation" OR "encapsulated pancreatic islets") AND FIRST_PDATE:[2022-01-01 TO 2026-12-24]',
    "direct": 'TITLE:(DiRECT AND remission) AND AUTH:Lean',
    "aid": 'TITLE:("automated insulin delivery" AND "type 2") AND (AUTH:Kudva OR AUTH:Pasquel OR PUB_TYPE:"Randomized Controlled Trial")',
    "main": 'TITLE:("stem cell-derived" OR "stem-cell-derived" OR "gene-edited" OR "pluripotent stem" OR "encapsulated" OR "macroencapsulated" OR "pancreatic endoderm") AND TITLE:(islet* OR diabetes OR "beta cells") AND (AUTH:Reichman OR AUTH:Carlsson OR AUTH:Ramzy OR AUTH:Keymeulen OR AUTH:Shapiro OR AUTH:Ludwig OR AUTH:Tuch)',
    "care": 'TITLE:("Standards of Care in Diabetes") AND TITLE:("pharmacologic" OR "obesity" OR "Diabetes technology" OR "Chronic Kidney") AND FIRST_PDATE:[2025-12-01 TO 2026-12-24]',
    "registry": {"query.cond":"Type 2 Diabetes","query.intr":"islets"},
    "trials": {"query.term":'("type 2 diabetes" OR T2DM) AND ("islet transplantation" OR "bioartificial pancreas" OR "E-islets" OR "islet cell transplantation" OR "stem cell-derived islets")'},
    "controls": {"filter.ids":"NCT04786262,NCT05791201,NCT03163511,NCT02239354"},
}


def fetch(url):
    for attempt in range(3):
        try:
            with urlopen(url, timeout=90) as response:
                return json.load(response)
        except (OSError, ValueError):
            if attempt == 2:
                raise
            sleep(4*(1+attempt))


def query(q, get=fetch):
    ct = isinstance(q, dict)
    if ct:
        base = 'https://clinicaltrials.gov/api/v2/studies'
        params = dict(q, pageSize=100, countTotal='true')
    else:
        base = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search'
        params = dict(query=q, format='json', pageSize=100, resultType='core')
    urls, rows = [], []
    while True:
        url = base + '?' + urlencode(params)
        if url in urls:
            raise ValueError('Repeated cursor')
        urls.append(url)
        data = get(url)
        batch = data['studies'] if ct else data['resultList']['result']
        total = data['totalCount'] if ct else data['hitCount']
        rows.extend(batch)
        token = data.get('nextPageToken' if ct else 'nextCursorMark')
        if len(rows) >= total or not token or not batch:
            break
        params['pageToken' if ct else 'cursorMark'] = token
    if total != len(rows):
        raise ValueError('Result count mismatch')
    return dict(urls=urls, retrieved=datetime.now(timezone.utc).isoformat(),
                hits=total, rows=rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('names', nargs='*')
    args = parser.parse_args()
    args.folder.mkdir(exist_ok=True, parents=True)

    def run(name):
        path = args.folder / (name+'.json')
        if path.exists():
            return
        try:
            data = query(QUERIES[name])
            path.write_text(json.dumps(data))
            print(name, data['hits'], flush=True)
            return 0
        except Exception as e:
            print(name, e, flush=True)
            return 1

    with ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(run, args.names or QUERIES))
    raise SystemExit(int(any(results)))
