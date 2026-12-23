"""Local 3-shot preview, requires ffmpeg and ffprobe. Never edits original takes."""
import sys,subprocess as sp,json,wave
from pathlib import Path
from fractions import Fraction
if len(sys.argv)!=2: raise SystemExit("mix.py <external run directory>")
kit=Path(__file__).resolve().parents[1]
p=kit/'07-Evidence/Pilot/pilot'
run=Path(sys.argv[1]).resolve(strict=True)
if run.is_relative_to(kit): raise SystemExit("Use an external run directory")
shots=json.loads((p/'production.json').read_text(encoding="utf8"))['shots']
if [s['id'] for s in shots]!=['14','16','17']: raise SystemExit('Invalid order')
args=[]; graph=[]; sub=[]
for i,s in enumerate(shots):
    video=run/(s['id']+'.mp4'); audio=p/(s['id']+'.wav')
    v=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_streams','-of','json',str(video)]))['streams'][0]
    if int(v['nb_read_frames'])<120 or Fraction(v['avg_frame_rate'])!=24 or (v['width'],v['height'])!=(1024,576):
        raise SystemExit('Expected 1024x576, 24 fps, >=120 frames: '+str(video))
    with wave.open(str(audio),'rb') as w: duration=w.getnframes()/w.getframerate()
    if not 0<duration<=4.3: raise SystemExit("Review audio timing: "+str(audio))
    args.extend(['-i',str(video),'-i',str(audio)])
    graph.append(f'[{2*i}:v:0]trim=end_frame=120,setpts=N/(24*TB),setsar=1[v{i}]')
    graph.append(f'[{2*i+1}:a:0]aresample=48000,adelay=600:all=1,apad,atrim=duration=5,asetpts=PTS-STARTPTS[a{i}]')
    sub.append(f"{i+1}\n00:00:{i*5:02},600 --> 00:00:{i*5+4:02},400\n{s['dialogue']}\n\n")
out=run/'mix';out.mkdir(exist_ok=False)
srt=out/'pilot.srt';srt.write_text(''.join(sub),encoding='utf8')
graph.append('[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]')
sp.run(['ffmpeg','-v','error','-xerror','-nostdin','-n',*args,'-i',str(srt),'-filter_complex',';'.join(graph),'-map','[v]','-map','[a]','-map','6:s:0','-r','24','-fps_mode','cfr','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-c:s','mov_text','-metadata:s:s:0','language=zho','-movflags','+faststart',str(out/'pilot.mp4')],check=True)
print(out/'pilot.mp4')
