"""Generate a clean working folder without inherited decisions."""
import argparse,csv
from pathlib import Path
from validate import ROOT,read
p=argparse.ArgumentParser()
p.add_argument('--name',required=True)
p.add_argument('--prefix',required=True)
p.add_argument('--out',type=Path,required=True)
a=p.parse_args()
if not a.prefix.isalnum():
    p.error('Use a short alphanumeric prefix.')
a.out.mkdir(parents=True,exist_ok=False)
(a.out/'README.md').write_text('# '+a.name+'\n\nDraft ISMS. Complete scope, owners and applicable law before scoring risks.\n',encoding='utf8')
for src in (ROOT/'docs').glob('*'):
    dest=a.out/(a.prefix+'-'+src.name)
    if src.suffix=='.csv':
        data=read(src.parent,src.stem)
        with dest.open('w',newline='',encoding='utf8') as f:
            w=csv.writer(f)
            w.writerow(data[0].keys())
            if src.stem=='07-soa':
                for row in data:
                    w.writerow([row['Control'],row['Working label']]+['']*6)
    else:
        title=src.read_text(encoding='utf8').splitlines()[0]
        dest.write_text(title+'\n\n'+a.name+' | Draft\n\n## Owner and approval\n\n## Scope and criteria\n\n## Decisions and supporting records\n\n## Next review\n',encoding='utf8')
