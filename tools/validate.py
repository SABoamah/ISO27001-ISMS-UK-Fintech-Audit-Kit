"""Run consistency checks on the simulated audit baseline."""
import csv
from pathlib import Path
from datetime import date
ROOT = Path(__file__).resolve().parents[1]

def read(folder, name):
    with (folder / (name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def check(ok, message):
    if not ok:
        raise ValueError(message)

def validate(root=ROOT):
    d = root/'docs'
    def indexed(file, key):
        rows = read(d,file)
        result = {r[key]:r for r in rows}
        check(rows and len(result)==len(rows) and '' not in result, file+' duplicate or missing IDs')
        for r in rows:
            check(None not in r and all(v and v.strip() for v in r.values()),file+' incomplete row '+str(r[key]))
        return result
    assets=indexed('04-assets','Asset')
    risks=indexed('05-risks','Risk')
    plans=indexed('06-treatment','Plan')
    soa=indexed('07-soa','Control')
    evidence=indexed('evidence','Evidence')
    work=indexed('14-checklist','Test')
    actions=indexed('16-actions','ID')
    expected={f'A.{g}.{i}' for g,n in [(5,37),(6,8),(7,14),(8,34)] for i in range(1,n+1)}
    check(set(soa)==expected,'Annex A references incomplete')
    check(set(plans)=={r['Plan'] for r in risks.values()},'Treatment plan coverage')
    for key,r in risks.items():
        check(r['Asset'] in assets,key+' asset')
        for prefix,score in [('Initial','Inherent'),('Current','Current')]:
            l,i=[int(r[prefix+' '+s]) for s in 'LI']
            check(1<=l<=5 and 1<=i<=5 and l*i==int(r[score]),key+' score')
        p=plans[r['Plan']]
        date.fromisoformat(p['Due'])
        check(p['Risk']==key and p['Owner']==r['Owner'] and p['Target']==r['Target'],key+' treatment')
        refs={c for c,v in soa.items() if v['Risk']==key and v['Applicable']=='Yes'}
        check(refs and refs==set(r['Controls'].split())==set(p['Controls'].split()),key+' control links')
    for key,c in soa.items():
        check(c['Risk'] in risks and (c['Applicable'],c['Status']) in [('No','Excluded'),('Yes','Partial'),('Yes','Implemented')],key+' applicability')
    for key,r in {**work,**actions}.items():
        check(r['Evidence'] in evidence and soa[r['Control']]['Risk']==r['Risk'],key+' trace')
    for key,w in work.items():
        if w['Result']!='Pass':
            a=actions[w['Result']]
            check(all(a[k]==w[k] for k in ['Risk','Control','Evidence','Clause']),key+' finding')
    for key,a in actions.items():
        date.fromisoformat(a['Due'])
        check(a['Grade'] in ['Major','Minor','OFI'] and a['Status'] in ['Open','Closed','Proposed'],key+' classification')
    return f"{len(soa)} controls, {len(risks)} risks, {len(work)} tests, {len(actions)} findings"

if __name__=='__main__':
    print(validate())
