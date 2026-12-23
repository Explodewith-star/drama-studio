"""Offline. Requires the pinned ArcReel environment with arcreel_market_core."""
from arcreel_market_core.endpoint_definition.validator import validate_definition
import json,copy
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'04-Contracts/ComfyUI'
def load(n):return json.loads((p/n).read_text(encoding='utf8'))
d=load('arcreel.endpoint.json')
for n in ['14','16','17']:
    cur=copy.deepcopy(d)
    cur['workflow']=load(n+'.api.json')
    result=validate_definition(cur)
    if not result.valid or result.warnings:raise RuntimeError(str(result))
    print(n,'PASS: ArcReel endpoint, no errors or warnings')
d['bindings']['start_image'][0]['node']='missing'
if validate_definition(d).valid:raise RuntimeError('Negative test failed')
print('PASS: missing LoadImage binding rejected. No GPU or service calls.')
