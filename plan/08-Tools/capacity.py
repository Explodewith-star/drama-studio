"""Estimate one batch on one volume. Use measured inputs; see S5."""
import sys, json, math
from pathlib import Path
if len(sys.argv)!=2:
    raise SystemExit('Usage: python -B 08-Tools/capacity.py 04-Contracts/capacity.example.json')
x=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
keys=set(json.loads((Path(__file__).resolve().parents[1]/'04-Contracts/capacity.example.json').read_text(encoding='utf-8')))
if set(x)!=keys:
    raise SystemExit('Invalid input fields: '+str(keys.symmetric_difference(x)))
for k,v in x.items():
    if type(v) not in (int,float) or not math.isfinite(v) or v<0:
        raise SystemExit('Invalid value: '+k)
    if k in {'episodes','shots_per_episode','backup_copies_on_same_volume'} and type(v)!=int:
        raise SystemExit('Integer required: '+k)
if (min(x['episodes'],x['shots_per_episode'],x['minutes_per_attempt'])<=0 or
    x['attempts_per_accepted']<1 or not 0<x['gpu_hours_per_day']<=24):
    raise SystemExit('Check count, duration, attempts and daily hours')
n=x['episodes']*x['shots_per_episode']
a=math.ceil(round(n*x['attempts_per_accepted'],9))
h=a*x['minutes_per_attempt']/60+x['load_hours']
growth=(a*x['retained_mib_per_attempt']+x['episodes']*x['extra_mib_per_episode'])/1024
required=growth*(1+x['backup_copies_on_same_volume'])+x['peak_temp_gib']+x['safety_gib']
ok=x['available_gib']>=required
print(json.dumps(dict(shots=n,attempts=a,gpu_hours=round(h,2),gpu_days_ceil=math.ceil(h/x['gpu_hours_per_day']),
    primary_growth_gib=round(growth,3),required_free_gib=round(required,3),space_check='OK' if ok else 'PAUSE',
    note='One volume only. Estimate excludes creative review, installation, external backups and fees.'),indent=2))
sys.exit(0 if ok else 2)
