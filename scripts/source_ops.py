"""Read locked public sources or private copies, never push or alter the upstream."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import tempfile
import sys
import platform
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
def require(ok, msg):
    if not ok:
        raise ValueError(str(msg))

def filehash(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b''):
            h.update(block)
    return h.hexdigest()

def git(repo, *cmd, raw=False):
    call = ['git', '-c', 'core.hooksPath='+os.devnull]
    if repo:
        call.extend(['-C', str(repo)])
    env = dict(os.environ, GIT_LFS_SKIP_SMUDGE='1', GIT_TERMINAL_PROMPT='0')
    p = sp.run(call+list(cmd), stdout=sp.PIPE, env=env)
    require(p.returncode==0,'Git failed: '+cmd[0])
    return p.stdout if raw else p.stdout.decode('utf8',errors='replace').strip()

def rows():
    return json.loads((ROOT/'manifests/repositories.lock.json').read_text(encoding='utf8'))['repositories']

def valid_url(url):
    require(re.fullmatch(r'https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\.git',url), 'Check repository URL')
    return url

def check(repo,row):
    sha=row['commit']
    require(re.fullmatch('[a-f0-9]{40}',sha),'Invalid pin')
    require(git(repo,'rev-parse','--is-shallow-repository')=='false','Shallow clone')
    require(git(repo,'rev-parse',sha+'^{commit}')==sha,'Missing locked commit')
    require(git(repo,'rev-parse',sha+'^{tree}')==row['tree'],'Tree mismatch')
    git(repo,'fsck','--full','--no-dangling')
    for name,expect in {**row['licenses'],**row.get('dependencies',{})}.items():
        data=git(repo,'show',sha+':'+name,raw=True)
        require(hashlib.sha256(data).hexdigest()==expect,'Source mismatch '+name)
    return {'name':row['name'],'commit':sha,'fsck':'PASS','tree':row['tree'],
            'heads':len(git(repo,'for-each-ref','--format=%(refname)','refs/heads').splitlines()),
            'tags':len(git(repo,'tag','--list').splitlines())}

def clone(folder,row,use_public):
    target=folder/(row['name']+'.git')
    url=valid_url(row['upstream' if use_public else 'private'])
    if target.exists():
        require(git(target,'remote','get-url','origin')==url,'Existing origin differs. Use another directory.')
    else:
        folder.mkdir(parents=True,exist_ok=True)
        git(None,'clone','--bare',url,str(target))
    return check(target,row)

def backup(repo,folder,row):
    check(repo,row)
    folder.mkdir(parents=True,exist_ok=True)
    path=folder/(row['name']+'.bundle')
    require(not path.exists() and not path.with_suffix('.sha256').exists(),'Use a new backup folder')
    require(not row.get('lfs') and not row.get('submodules'),'Separate LFS or submodule backup required')
    git(repo,'bundle','create',str(path),'--branches','--tags','HEAD')
    git(repo,'bundle','verify',str(path))
    digest=filehash(path)
    path.with_suffix('.sha256').write_text(digest+'  '+path.name+'\n',encoding='ascii')
    return {'name':row['name'],'bundle_sha256':digest}

def restore_check(folder,row):
    path=folder/(row['name']+'.bundle')
    require(filehash(path)==path.with_suffix('.sha256').read_text().split()[0],'Bad bundle checksum')
    with tempfile.TemporaryDirectory() as td:
        clone_path=Path(td)/'check.git'
        git(None,'clone','--mirror',str(path),str(clone_path))
        return check(clone_path,row)

def upstream(repo,row,fetch):
    url=valid_url(row['upstream'])
    if fetch:
        git(repo,'fetch','--no-tags',url,'refs/heads/'+row['default_branch']+':refs/remotes/source-review/'+row['default_branch'])
        head=git(repo,'rev-parse','refs/remotes/source-review/'+row['default_branch'])
    else:
        head=git(repo,'ls-remote','--exit-code',url,'HEAD').split()[0]
    return {'name':row['name'],'upstream_head':head,'same_as_pin':head==row['commit'],'action':'review only'}

def license_diff(repo,row):
    ref='refs/remotes/source-review/'+row['default_branch']
    sha=git(repo,'rev-parse','--verify',ref+'^{commit}')
    names=git(repo,'diff','--name-only',row['commit'],sha).splitlines()
    changed=[n for n in names if re.search('licen[cs]e|copying|notice|copyright|third.party',n,re.I)]
    return {'name':row['name'],'review':sha,'paths_for_review':changed,'manual_review':True}

def probe():
    out={'system':platform.platform(),'python':platform.python_version(),'free_gib':round(shutil.disk_usage(ROOT).free/2**30,1)}
    for exe in ('git','git-lfs','ffmpeg','ffprobe','nvidia-smi','docker'):
        out[exe]=bool(shutil.which(exe))
    if out['nvidia-smi']:
        p=sp.run(['nvidia-smi','--query-gpu=name,driver_version,memory.total,memory.free','--format=csv'],capture_output=True,text=True)
        out['gpu']=p.stdout.strip() if not p.returncode else 'GPU QUERY FAILED'
    if sys.platform=='win32':
        p=sp.run(['powershell.exe','-NoProfile','-Command','Get-CimInstance Win32_OperatingSystem | Select-Object TotalVisibleMemorySize,FreePhysicalMemory | ConvertTo-Json -Compress'],capture_output=True,text=True)
        out['memory_kib']=json.loads(p.stdout) if p.returncode==0 else 'QUERY FAILED'
    return out

def deps():
    out={}
    for group in ('dependencies','models','workflows'):
        for item in json.loads((ROOT/'manifests'/(group+'.lock.json')).read_text(encoding='utf8'))['files']:
            path=item.get('relative')
            if not path:
                out[item['name']]='PENDING LOCAL CHECK'
                continue
            f=ROOT/path
            require(f.is_file() and filehash(f)==item['sha256'], 'Mismatch: '+path)
            out[path]='PASS'
    return out

def status():
    return {'milestones':json.loads((ROOT/'manifests/status.json').read_text(encoding='utf8')),
            'pins':{r['name']:r['commit'] for r in rows()}}

def main(action):
    ap=argparse.ArgumentParser()
    ap.add_argument('--sources',type=Path,default=ROOT.parent/'sources')
    ap.add_argument('--backup',type=Path,default=ROOT.parent/'backup')
    ap.add_argument('--only',choices=[r['name'] for r in rows()])
    if action=='clone_repositories':ap.add_argument('--public-source',action='store_true')
    if action=='sync_upstream':ap.add_argument('--fetch-review',action='store_true')
    opts=ap.parse_args()
    folder=opts.sources.resolve()
    store=opts.backup.resolve()
    if action in ('check_environment','project_status','check_dependencies'):
        data={'check_environment':probe,'project_status':status,'check_dependencies':deps}[action]()
    else:
        data=[]
        for row in rows():
            if opts.only and row['name']!=opts.only:continue
            repo=folder/(row['name']+'.git')
            res={'clone_repositories':lambda:clone(folder,row,opts.public_source),
                 'verify_sources':lambda:check(repo,row),
                 'backup_sources':lambda:backup(repo,store,row),
                 'verify_backup':lambda:restore_check(store,row),
                 'sync_upstream':lambda:upstream(repo,row,opts.fetch_review),
                 'check_license_changes':lambda:license_diff(repo,row)}[action]()
            data.append(res)
    print(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'action':action,'result':data},ensure_ascii=False,indent=2))

