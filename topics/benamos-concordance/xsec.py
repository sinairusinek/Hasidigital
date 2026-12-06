import json,subprocess,time,sys
BASE="https://haifa.primo.exlibrisgroup.com/primaws/rest/pub/pnxs"
def q(query, facet=None):
    a=['curl','-s','--get',BASE,'--data-urlencode','vid=972HAI_MAIN:IFA',
       '--data-urlencode','tab=IFA','--data-urlencode','scope=IFA',
       '--data-urlencode',f'q=any,contains,{query}','--data-urlencode','limit=1',
       '--data-urlencode','lang=en','--data-urlencode','pcAvailability=false']
    if facet: a+=['--data-urlencode',f'multiFacets=facet_{facet}']
    return json.loads(subprocess.run(a,capture_output=True,text=True).stdout)

# For each Hebrew genre, how many have NO AT type (genre='אין')?
print('Hebrew genre -> share with NO AT type assigned')
print(f"{'genre':22s} {'total':>7s} {'untyped':>8s} {'%':>6s}")
for g in ['אגדת קודש','אגדת קדושים','אנקדוטה ובדיחה','נובלה','אגדה ריאליסטית','מעשיה','סיפור אישי','אגדת שדים','משל','אגדת מקום']:
    d=q(g)
    tot=d['info']['total']
    un=0
    for f in d.get('facets',[]):
        if f.get('name')=='genre':
            for v in f.get('values',[]):
                if v.get('value') in ('אין','חסר','עדיין לא נקבע'):
                    un+=int(v.get('count',0))
    pc=f'{100*un/tot:.0f}%' if tot else '-'
    print(f'{g:22s} {tot:7d} {un:8d} {pc:>6s}')
    time.sleep(1.2)
