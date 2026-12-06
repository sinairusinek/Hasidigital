"""Harvest IFA facet distributions (aggregate counts only, no per-record data)."""
import json, subprocess, sys, time

BASE = "https://haifa.primo.exlibrisgroup.com/primaws/rest/pub/pnxs"
FIELDS = {
    'genre': 'AT type class (English)',
    'lds70': 'Hebrew genre',
    'lds81': 'community of origin',
    'lds73': 'character types (generic)',
    'lds72': 'named characters',
    'lds77': 'spatial setting',
    'lds76': 'customs',
    'lds79': 'time setting',
    'lds84': 'narrative formulae / devices',
    'lds71': 'opening formula',
    'lds78': 'historical period',
    'lds82': 'collector',
    'lds62': 'narrator',
    'creationdate': 'year recorded',
}

def fetch(q):
    args = ['curl','-s','--get',BASE,
        '--data-urlencode','vid=972HAI_MAIN:IFA',
        '--data-urlencode','tab=IFA','--data-urlencode','scope=IFA',
        '--data-urlencode',f'q=any,contains,{q}',
        '--data-urlencode','limit=1','--data-urlencode','lang=en',
        '--data-urlencode','pcAvailability=false']
    return json.loads(subprocess.run(args, capture_output=True, text=True).stdout)

d = fetch('אסעי')
total = d['info']['total']
print(f'total: {total}', file=sys.stderr)

res = {'_meta': {'query':'אסעי','total_records':total,
                 'harvested': time.strftime('%Y-%m-%d'),
                 'source':'Haifa IFA public Primo API',
                 'note':'aggregate facet counts only; no per-record data retrieved'}}
for f in d.get('facets', []):
    name = f.get('name')
    if name not in FIELDS: continue
    vals=[{'value':v.get('value'),'count':int(v.get('count',0))} for v in f.get('values',[])]
    res[name]={'description':FIELDS[name],'n_values_returned':len(vals),'values':vals}
json.dump(res, open('ifa_facets.json','w'), ensure_ascii=False, indent=1)
for k,v in res.items():
    if k!='_meta':
        tot=sum(x['count'] for x in v['values'])
        print(f"{k:13s} {v['description']:32s} {v['n_values_returned']:4d} values, sum={tot}")
