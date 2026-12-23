"""Offline checks. Does not install packages, start services or change files."""
import argparse, hashlib, json, math, shutil, subprocess, sys, wave
from pathlib import Path
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[1]

def run(command, timeout=60):
    p = subprocess.run(command, capture_output=True, text=True, encoding='utf-8',
                       errors='replace', timeout=timeout)
    if p.returncode:
        raise RuntimeError(f"{Path(command[0]).name} exited {p.returncode}: {p.stderr[-500:]}")
    return p.stdout

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1<<20), b''):
            h.update(block)
    return h.hexdigest()

def verify():
    checked = []
    for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ', 1)
        p = (ROOT/name).resolve()
        if not p.is_relative_to(ROOT) or digest(p) != expected:
            raise ValueError('Invalid file: '+name)
        checked.append(name)
    for name in ['14','16','17']:
        with wave.open(str(ROOT/'pilot'/(name+'.wav')), 'rb') as stream:
            if stream.getnframes() < 1 or stream.getframerate()!=24000 or stream.getnchannels()!=1:
                raise ValueError('WAV '+name)
    if not checked:
        raise ValueError('Empty manifest')
    return {'checked':checked}

def env():
    import torch, torchvision, torchaudio
    if not torch.cuda.is_available():
        raise RuntimeError('PyTorch cannot access CUDA')
    if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):
        raise FileNotFoundError('ffmpeg or ffprobe')
    # Tiny operation only. No model or synthetic stress test.
    result = (torch.tensor([2.0],device='cuda')*2).item()
    if result != 4:
        raise RuntimeError('CUDA scalar check failed')
    return dict(python=sys.version.split()[0], torch=torch.__version__,
                torchvision=torchvision.__version__, torchaudio=torchaudio.__version__,
                cuda=torch.version.cuda, gpu=torch.cuda.get_device_name(),
                vram_mib=round(torch.cuda.get_device_properties(0).total_memory/1048576),
                ffmpeg=run(['ffmpeg','-version']).splitlines()[0],
                ffprobe=run(['ffprobe','-version']).splitlines()[0])

def media(args):
    path = str(Path(args.file).resolve(strict=True))
    data = json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',path]))
    videos = [s for s in data['streams'] if s['codec_type']=='video' and not s.get('disposition',{}).get('attached_pic')]
    audios = [s for s in data['streams'] if s['codec_type']=='audio']
    if not videos or (not audios and not args.allow_silent):
        raise ValueError('Missing picture or required audio')
    v = videos[0]
    fps = float(Fraction(v['avg_frame_rate']))
    w,h = int(v['width']), int(v['height'])
    sec = float(v.get('duration') or data['format']['duration'])
    if not (math.isfinite(sec) and args.low <= sec <= args.high and fps>0 and w>0 and h>0):
        raise ValueError(f'Unexpected file parameters: {w}x{h}, {fps}fps, {sec}s')
    if args.fps and abs(fps-args.fps)>0.1:
        raise ValueError(f'Unexpected frame rate {fps}')
    if args.size and args.size != str(w)+'x'+str(h):
        raise ValueError(f'Unexpected size {w}x{h}')
    run(['ffmpeg','-nostdin','-v','error','-xerror','-i',path,'-map','0:v:0',
         '-map','0:a:0?','-f','null','-'],timeout=300)
    return dict(name=Path(path).name, dimensions=[w,h], fps=round(fps,3),seconds=sec,
                audio=[s['codec_name'] for s in audios],subtitles=[s['codec_name'] for s in data['streams'] if s['codec_type']=='subtitle'],
                sha256=digest(Path(path)), scope='stream, duration and decode only')

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest='action',required=True)
    sub.add_parser('verify')
    sub.add_parser('env')
    m = sub.add_parser('media')
    m.add_argument('file')
    m.add_argument('--low', type=float, default=0.2)
    m.add_argument('--high', type=float, default=180)
    m.add_argument('--fps', type=float)
    m.add_argument('--size')
    m.add_argument('--allow-silent', action='store_true')
    a = parser.parse_args()
    try:
        detail = verify() if a.action=='verify' else env() if a.action=='env' else media(a)
        print(json.dumps({'status':'PASS',**detail}))
        return 0
    except Exception as e:
        print(json.dumps({'status':'FAIL','message':str(e)}))
        return 1

if __name__=='__main__':
    sys.exit(main())
