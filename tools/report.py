"""Build an offline HTML research reader and a printable type 2 evidence brief."""
import csv
from html import escape
from pathlib import Path
import subprocess
import sys

from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = dict(experiment='Delay experiments', type2='Type 2 evidence', translation='Trial and sensor findings',
                engineering='Instrument concept', results='Diffusion model',
                plan='Research plan', evidence='Background studies',
                family='Terminology', search='Methods', index='Search records')

CSS = """
*{box-sizing:border-box}
body{margin:auto;color:#183045;font:17px/1.58 "DejaVu Sans",sans-serif;max-width:1040px;padding:4vw}
header{padding:2.25em;background:#103146;color:white;border-radius:12px}
header b{letter-spacing:.12em;color:#7cdfcd;font-size:.82em}
header p{font-size:2.1em;line-height:1.12;letter-spacing:-.03em;margin:.45em 0}
nav{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));gap:.6em;margin-top:1em}
nav a{background:#ebf5f4;padding:12px;text-decoration:none;border-radius:8px}
h1,h2,h3{color:#103146;line-height:1.22;letter-spacing:-.025em;break-after:avoid}
h1{border-top:4px solid #168579;padding-top:.5em;margin-top:1.7em}h2{margin-top:1.4em;color:#116559}
a{color:#07685b;text-underline-offset:3px}table{border-collapse:collapse;font-size:.86em;width:100%}
th,td{text-align:left;padding:.65em;vertical-align:top;border:1px solid #dbe5e9}
th{background:#15394a;color:white}tr:nth-child(even){background:#f1f7f7}
tr,li{break-inside:avoid}li{margin-bottom:.65em}pre{overflow:auto;font-size:.86em}
input,select{font:inherit;border:1px solid #98bcb3;padding:.5em;max-width:100%}
article{padding:.85em 0;border-bottom:1px solid #ddd;overflow-wrap:anywhere}
small{display:block;color:#466272}#count{padding:.6em 0}#filters{background:white;position:sticky;top:0;padding:.6em 0}
@media(max-width:760px){table{overflow:auto;display:block}td{min-width:9em}header{padding:1em}}
@page{size:A4;margin:18mm 17mm 19mm;@top-left{content:"RESEARCH     /     TYPE 2 DIABETES";color:#166359;font:8pt "DejaVu Sans";letter-spacing:1pt}
@bottom-left{content:"Evidence brief      •      25 December 2026";font:8pt "DejaVu Sans";color:#486475}
@bottom-right{content:counter(page);font:8pt "DejaVu Sans"}}
@media print{body{padding:0;font-size:10.5pt;line-height:1.46}h1{font-size:19pt;margin-top:0}
h2{font-size:15pt}table{font-size:9.5pt}a{font-weight:bold}th,td{padding:.57em}
#interpreting-the-result,#what-must-an-implant-improve-on,#a-credible-type-2-development-target{break-before:page;margin-top:0}}
"""
FILTER = r"""
const q=document.querySelector('#q'),db=document.querySelector('#db'),rows=[...document.querySelectorAll('article')];
function update(){
  const words=q.value.toLowerCase().trim().split(/\s+/);
  let n=0;
  for(const row of rows){
    row.hidden=!!((db.value&&row.dataset.db!==db.value)||!words.every(w=>row.textContent.toLowerCase().includes(w)));
    if(!row.hidden)n++;
  }
  document.querySelector('#count').textContent=n+' of '+rows.length+' records';
}
q.oninput=db.onchange=update;
update();
"""


def document(body):
    return ('<!doctype html><html lang="en"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Bioartificial pancreas | Research notebook</title>'
            f'<style>{CSS}</style><body>{body}</body></html>')


def chapter(key):
    return subprocess.check_output(['pandoc','-f','gfm','-t','html5','--wrap=none',
                                    ROOT/'research'/f'{key}.md'],text=True)


def build(out):
    out.mkdir(parents=True,exist_ok=True)
    HTML(string=document(chapter('type2'))).write_pdf(out/'Type-2-brief.pdf')
    html = ['<header id="top"><b>RESEARCH NOTEBOOK &nbsp; / &nbsp; DEC 2026</b>'
            '<p>Bioartificial pancreas</p>Type 2 evidence and engineering priorities</header><nav>']
    for i,(key,title) in enumerate(CHAPTERS.items(),1):
        html.append(f'<a href="#{key}">{i:02} &nbsp; {title}</a>')
    html.append('</nav>')
    for key in CHAPTERS:
        if key != 'index':
            html.append(f'<section id="{key}">{chapter(key)}<a href="#top">↑ Contents</a></section>')
    html.append('<section id="index"><h1>Search the index</h1>'
                '<p>Includes background and unrelated hits. Retrieval does not imply endorsement or full-text review.</p>'
                '<div id="filters"><input type="search" id="q" placeholder="Title, trial, DOI, keyword" aria-label="Search records"> '
                '<select id="db" aria-label="Database"><option value="">Both databases</option><option>Europe PMC</option>'
                '<option>ClinicalTrials.gov</option></select><div id="count" aria-live="polite"></div></div>')
    with (ROOT/'research/index.csv').open() as f:
        for row in csv.DictReader(f):
            key,db,when,title,status,doi,url,queries=map(escape,row.values())
            html.append(f'<article data-db="{db}"><small>{db} · {when} · {status}</small>'
                        f'<a href="{url}">{title}</a><small>{key} &nbsp; {doi} &nbsp; {queries}</small></article>')
    html.append(f'</section><script>{FILTER}</script>')
    (out/'Research.html').write_text(document('\n'.join(html)))


if __name__ == '__main__':
    build(Path(sys.argv[1]))
