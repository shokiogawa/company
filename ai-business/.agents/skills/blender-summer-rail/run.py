"""Run from anywhere with Python 3.12. No host-specific LLM tools."""
import argparse, hashlib, pathlib, shutil, subprocess, sys, os, json
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('mode', choices=['preview','film','finish','check'])
p.add_argument('--out', type=Path, default=Path('summer-output'))
p.add_argument('--samples',type=int,default=3)
p.add_argument('--threads',type=int,default=8)
args=p.parse_args()
if min(args.samples,args.threads)<1:p.error('use positive numbers')
src=Path(__file__).resolve().parent/'scripts'
out=args.out.resolve()
out.mkdir(exist_ok=True,parents=True)
if out==src:sys.exit('Choose a separate output directory')
def call(*cmd,**kw):
 subprocess.run(cmd,cwd=out,check=True,**kw)
def validate():
 import json
 streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(out/'Evening.mp4')]))['streams']
 v=next(x for x in streams if x['codec_type']=='video')
 a=next(x for x in streams if x['codec_type']=='audio')
 assert (v['width'],v['height'],int(v['nb_frames']),v['r_frame_rate'])==(1280,720,240,'24/1')
 assert abs(float(v['duration'])-10)<.01 and a['channels']==2
 call('ffmpeg','-v','error','-xerror','-i','Evening.mp4','-f','null','-')
 print('OK: 1280x720, 240 frames, 24 fps, 10 s, stereo')
if args.mode=='check':
 validate();sys.exit()
signature=hashlib.sha256((src/'valley.py').read_bytes()+str(args.samples).encode()).hexdigest()
cache=out/'.scene-hash'
frames=out/'frames'
if frames.exists() and any(frames.glob('*.png')) and (not cache.exists() or cache.read_text()!=signature):
 sys.exit('Scene changed or frames unknown. Choose a new --out to avoid mixing takes.')
frames.mkdir(exist_ok=True)
cache.write_text(signature)
for name in ['valley','sky','sound','finish']:
 shutil.copyfile(src/(name+'.py'),out/(name+'.py'))
py=sys.executable
preview=args.mode=='preview'
if args.mode!='finish':
 call(py,'sky.py')
 call('blender','-b','--factory-startup','-t',str(args.threads),'--python-exit-code','1','-P',str(out/'valley.py'),env=dict(os.environ,SPP=str(args.samples),FIRST='121' if preview else '1',LAST='121' if preview else '240'))
if preview:
 call(py,'finish.py','--preview')
else:
 from PIL import Image
 for i in range(1,241):
  with Image.open(frames/f'{i:04d}.png') as im:im.verify()
 call(py,'sound.py')
 call(py,'finish.py')
 validate()
