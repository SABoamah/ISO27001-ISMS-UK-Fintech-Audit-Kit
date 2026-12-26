"""Check follow-up rows in a disposable copy before writing."""
import argparse,csv,tempfile,shutil,os
from pathlib import Path
from validate import ROOT,read,validate

def main():
    p=argparse.ArgumentParser()
    p.add_argument('source',type=Path)
    dest=p.add_mutually_exclusive_group()
    dest.add_argument('--append',action='store_true')
    dest.add_argument('--out',type=Path)
    p.add_argument('--kit',type=Path,default=ROOT)
    a=p.parse_args()
    target=a.kit/'docs'/'16-actions.csv'
    with a.source.open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    original=read(a.kit/'docs','16-actions')
    if not rows or any(set(r)!=set(original[0]) or any(not v or v.lstrip().startswith(('=','+','-','@')) for v in r.values()) for r in rows):
        p.error('Use complete rows and the sample columns without formula prefixes')
    def write(f,data):
        writer=csv.DictWriter(f,fieldnames=list(original[0]))
        writer.writeheader()
        writer.writerows(data)
    with tempfile.TemporaryDirectory(dir=target.parent.parent) as folder:
        trial=Path(folder)
        shutil.copytree(target.parent,trial/'docs')
        stage=trial/'docs'/target.name
        with stage.open('w',newline='',encoding='utf8') as f:
            write(f,original+rows)
        print(validate(trial))
        if a.append:
            os.replace(stage,target)
        elif a.out:
            with a.out.open('x',newline='',encoding='utf8') as f:
                write(f,rows)
        else:
            print('Dry run only. No changes.')
if __name__=='__main__':
    main()
