"""Read-only comparison against both S0 capture and the import-time upstream."""
import argparse, json, sys
from pathlib import Path
from source_ops import ROOT, git, rows, valid_url

def parse(text):
    result = {}
    for line in text.splitlines():
        sha, ref = line.split(maxsplit=1)
        if len(sha)!=40 or ref in result or not ref.startswith(('refs/heads/','refs/tags/')):
            raise ValueError('Invalid or duplicate ref: '+ref)
        result[ref]=sha
    return result

def reference(row):
    folder=ROOT/'manifests'/'refs'
    captured=parse((folder/(row['name']+'.txt')).read_text(encoding='utf8'))
    changes=folder/(row['name']+'.import.txt')
    if changes.exists():
        captured.update(parse(changes.read_text(encoding='utf8')))
    return captured

def compare(expected, actual):
    missing=sorted(expected.keys()-actual.keys())
    changed={k:[expected[k],actual[k]] for k in sorted(expected.keys() & actual.keys()) if expected[k]!=actual[k]}
    return dict(checked=len(expected),missing=missing,changed=changed,
                additional=sorted(actual.keys()-expected.keys()),ok=not missing and not changed)

def run():
    p=argparse.ArgumentParser()
    p.add_argument('--only',choices=[r['name'] for r in rows()])
    p.add_argument('--sources',type=Path,help='Read local bare clones instead of remote refs')
    args=p.parse_args()
    result={}
    for row in rows():
        n=row['name']
        if args.only and args.only!=n:continue
        if args.sources:
            data=git(args.sources/(n+'.git'),'show-ref','--heads','--tags')
        else:
            data=git(None,'ls-remote','--refs','--heads','--tags',valid_url(row['private']))
        result[n]=compare(reference(row),parse(data))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if all(r['ok'] for r in result.values()) else 1

if __name__=='__main__':
    sys.exit(run())
