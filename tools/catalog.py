"""Index complete searches by source identifier, retaining all query memberships."""
import csv
import json
from html import unescape
from pathlib import Path
import re
import sys
from review import QUERIES


def build(folder, dest):
    studies, searches = {}, []
    for name, query in QUERIES.items():
        data = json.loads((folder / (name + '.json')).read_text())
        if len(data['rows']) != data['hits']:
            raise ValueError(f"{name}: incomplete results")
        trials = isinstance(query, dict)
        db = "ClinicalTrials.gov" if trials else "Europe PMC"
        searches.append([name, db, data['retrieved'], data['hits'], data['urls'][0]])
        seen = set()
        for row in data['rows']:
            if trials:
                p = row['protocolSection']
                i = p['identificationModule']
                key = i['nctId']
                title = i['briefTitle']
                url = 'https://clinicaltrials.gov/study/' + key
                status = p['statusModule']
                when = status['lastUpdatePostDateStruct']['date']
                details = status['overallStatus']
                doi = ''
            else:
                key = row['source'] + '/' + row['id']
                title = unescape(re.sub('<[^>]*>', '', unescape(row['title'])))
                url = 'https://europepmc.org/article/' + key
                when = row.get('firstPublicationDate', row.get('pubYear', ''))
                details = row.get('journalInfo', {}).get('journal', {}).get('title', '')
                doi = row.get('doi', '')
            if key in seen:
                raise ValueError(f'{name}: duplicated record {key}')
            seen.add(key)
            entry = studies.setdefault(key, [key, db, when, title, details, doi, url, []])
            entry[-1].append(name)
    dest.mkdir(exist_ok=True)
    with (dest/'queries.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['search','database','retrieved_utc','hits','request'])
        w.writerows(searches)
    with (dest/'index.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['record','database','publication_or_registry_update','title','journal_or_status','doi','url','searches'])
        for key, row in sorted(studies.items()):
            w.writerow(row[:-1]+[' '.join(row[-1])])
    for db in ['Europe PMC','ClinicalTrials.gov']:
        print(db, sum(row[3] for row in searches if row[1]==db), 'hits,',
              sum(row[1]==db for row in studies.values()), 'distinct records')


if __name__ == '__main__':
    build(Path(sys.argv[1]), Path(sys.argv[2]))
