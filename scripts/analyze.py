#!/usr/bin/env python3
"""Offline consistency validation and deterministic summaries for the curated catalog."""
import csv,json,collections
from pathlib import Path
from urllib.parse import urlsplit
root=Path(__file__).resolve().parents[1]
def load(name):
 with (root/'data'/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
r=load('resource_catalog.csv'); p=load('literature_index.csv'); l=load('link_register.csv'); s=load('screening_log.csv'); o=load('reported_results.csv')
ids={x['resource_id'] for x in r}; keys={x['citation_key'] for x in p}
assert len(ids)==len(r) and len(keys)==len(p)
assert all(x['primary_year'] in ('2024','2025','2026') for x in r) and all(x['year'] in ('2024','2025','2026') for x in p)
assert all(set(x['citation_keys'].split('; '))<=keys for x in r)
assert all(x['citation_key'] in keys for x in o)
assert all(x['data_or_benchmark_url'] or x['code_url'] for x in r)
assert all(urlsplit(x['url']).scheme=='https' and urlsplit(x['url']).netloc for x in l)
assert all(x['resource_or_paper'] in ids|keys for x in l)
u=sorted({x['url'] for x in l})
counts=lambda vals:dict(sorted(collections.Counter(vals).items()))
summary={'cutoff':'2026-12-24','resources':len(r),'references':len(p),'link_associations':len(l),'unique_catalog_urls':len(u),'resources_by_year':counts(x['primary_year'] for x in r),'resources_by_category':counts(x['category'] for x in r),'year_category':{y:{g:sum(x['primary_year']==y and x['category']==g for x in r) for g in 'ABC'} for y in ('2024','2025','2026')},'references_by_year':counts(x['year'] for x in p),'literature_roles':counts(x['review_role'] for x in p),'publication_types':counts(x['publication_type'] for x in p),'access_evidence':counts(x['access_evidence'] for x in r),'partial_release_count':sum(x['release_scope']=='partial release' for x in r),'resources_with_data_route':sum(bool(x['data_or_benchmark_url']) for x in r),'resources_with_code_route':sum(bool(x['code_url']) for x in r),'resources_with_both_routes':sum(bool(x['data_or_benchmark_url'] and x['code_url']) for x in r),'link_roles':counts(x['role'] for x in l),'url_hosts':counts(urlsplit(x).netloc for x in u),'screening_decisions':counts(x['decision'] for x in s),'reported_result_rows':len(o)}
(root/'analysis'/'summary.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
lines=['# Catalog analysis','', 'Counts refer to the curated snapshot, not web-wide prevalence or independently executed benchmarks.','', '| Year | Direct (A) | Perception (B) | State/network (C) | Total resources | References |','|---|---:|---:|---:|---:|---:|']
for y,v in summary['year_category'].items():lines.append(f"| {y} | {v['A']} | {v['B']} | {v['C']} | {sum(v.values())} | {summary['references_by_year'][y]} |")
lines.extend(['','## Access and artifact coverage','',f"- {summary['link_associations']} resource/publication-to-URL associations; {summary['unique_catalog_urls']} distinct recorded URLs (excluding screened-out candidates).", f"- {summary['resources_with_data_route']} resources have a documented data/benchmark route; {summary['resources_with_code_route']} have a code/implementation route; {summary['resources_with_both_routes']} have both. A shared URL may provide both roles.",f"- {summary['access_evidence'].get('landing_retrieved',0)} have a retrievable relevant landing page; {summary['access_evidence'].get('primary_record_indexed',0)} have indexed primary data records; {summary['access_evidence'].get('publisher_documented',0)} have publisher-documented access routes that could not be directly retrieved.", f"- {summary['partial_release_count']} explicitly partial release. Other release descriptions are claims in documentation, not confirmed full downloads.", '', '## Literature types and roles',''])
for k,v in summary['publication_types'].items():lines.append(f'- {k}: {v}')
for k,v in summary['literature_roles'].items():lines.append(f'- {k}: {v}')
lines.extend(['','## Interpretation','','Direct planning resources include executable mission tests, plan-only records and summary artifacts; only task-specific outcomes establish performance under the stated protocol. Observation, localization, mapping and networking resources measure component capabilities. Recorded paths are not counterfactual execution; simulated tasks, field summaries, synthetic reconstructions and actual sensor streams must remain distinct. The seven quantitative comparison rows retain their original evaluation settings and are not pooled.', '', '## URL hosts (unique entries)',''])
for k,v in sorted(summary['url_hosts'].items(),key=lambda x:(-x[1],x[0])):lines.append(f'- {k}: {v}')
lines.extend(['','## Follow-up screening','','Four pending candidates and six selected exclusions are logged separately; this is not a census of all rejected search results.','','No raw files were downloaded; the optional checker tests live HTTP accessibility only.'])
(root/'analysis'/'analysis.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2,ensure_ascii=False))
