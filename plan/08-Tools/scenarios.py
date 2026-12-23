"""Synthetic examples only. No connection to the production system."""
from pathlib import Path
import json
base = Path(__file__).resolve().parents[1]/'04-Contracts'
def read(name):
    return json.loads((base/name).read_text(encoding='utf-8'))
def test(ok,label):
    if not ok:
        raise SystemExit('FAIL: '+label)
j = read('jade.json')
def known(ep, viewer, rev):
    return j['truth'] if ep >= j['reveal'][rev if viewer=='hero' else viewer] else None
changes = [(ep,v) for ep in range(1,201) for v in ['hero','audience','villain']
           if known(ep,v,'old')!=known(ep,v,'new')]
test(changes==[(i,'hero') for i in range(150,155)],'revision')
for v,rev,t in [('hero','old',150),('hero','new',155),('villain','new',112),('audience','old',112)]:
    test(known(t-1,v,rev) is None and known(t,v,rev)==j['truth'],v)
def master(ep):
    return {v for v,t in j['master'].items() if ep>=t}
test(not master(67) and master(68)==master(129)=={'world'} and
     master(130)==master(159)=={'world','audience'} and 'hero' in master(160),'master')
o = j['owner']
def change(ep):
    return o['from']<=ep<o['until'] and o['after']!=o['before']
test(not change(88) and change(89) and change(179) and not change(180),'interval')
test([r['ep'] for r in j['owner_cases'] if change(r['ep']) and r['expected']=='REVIEW']==[89,92,105,112],'review')
print('PASS: 200 episodes x 3 views. Hero change only at 150-154. Master and holder boundaries OK.')
m = read('impact.json')
for mode in ['post','lip']:
    edges = m['base_edges']+(m['lip_edges'] if mode=='lip' else [])
    pending, affected = [m['changed']], set()
    while pending:
        x = pending.pop()
        for parent,child in edges:
            if parent==x and child not in affected:
                affected.add(child)
                pending.append(child)
    test(affected==set(m[mode+'_expected']) and not affected.intersection({'v14','v16'}),mode)
    print('PASS:',mode,sorted(affected))
print('Synthetic fixtures only. No media rendered or story service queried.')
