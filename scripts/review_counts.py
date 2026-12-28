"""Recalculate manuscript catalog statistics (Python 3.10+, stdlib)."""
from pathlib import Path
from collections import Counter
import csv, json
base=Path(__file__).resolve().parent
data=base if (base/'resource_catalog.csv').exists() else base.parent/'data'
def read(p):
    with (data/p).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
resources=read('resource_catalog.csv')
sources=read('literature_index.csv')
matrix=read('benchmark_design_matrix.csv')
bygroup={}
for group in 'ABCDE':
    r=[r for r in resources if r['category']==group]
    bygroup[group]={'n':len(r),'data':sum(bool(x['data']) for x in r),'code':sum(bool(x['code']) for x in r),'both':sum(bool(x['data'] and x['code']) for x in r)}
a=[r for r in matrix if r['category']=='A']
coverage={x['resource_id'] for x in a if x['coverage']=='direct'}
adapt={x['resource_id'] for x in a if x['adaptation']=='direct'}
stats={'resource_count':len(resources),'source_records':len(sources),'resource_years':dict(sorted(Counter(r['year'] for r in resources).items())),
       'group_access':bygroup,'direct_planning_coverage_ids':sorted(coverage),'direct_planning_adaptation_ids':sorted(adapt),
       'direct_planning_both_ids':sorted(coverage&adapt),
       'unique_url_strings':len(read('unique_urls.csv')),'normalized_github_repos':len(read('github_repository_index.csv')),
       'screening_decisions':len(read('screening_log.csv')),'licenses_not_assessed':sum(r['license']=='not assessed' for r in resources)}
assert stats['resource_count']==53 and stats['source_records']==87
assert len(coverage)==9 and len(adapt)==5 and coverage&adapt=={'A11','A15'}
assert [sum(v[i] for v in bygroup.values()) for i in ('n','data','code','both')]==[53,44,26,17]
refs=read('manuscript_references.csv')
stats.update(manuscript_reference_count=len(refs),
             catalog_records_cited=sum(r['catalog_record']=='yes' for r in refs),
             contextual_references=sum(r['catalog_record']=='no' for r in refs),
             catalog_records_not_cited=sum(r['citation_status']=='catalog only' for r in sources),
             link_associations=len(read('link_register.csv')),
             reported_current=sum(r['citation_status']=='cited' for r in read('reported_results.csv')),
             reported_total=len(read('reported_results.csv')))
print(json.dumps(stats,indent=2,ensure_ascii=False))
