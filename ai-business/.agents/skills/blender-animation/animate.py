"""Portable Python entry point. Blender is a child process, not a pip dependency."""
from pathlib import Path
from fractions import Fraction
import argparse, hashlib, json, re, shutil, subprocess, sys, tempfile

ROOT = Path(__file__).resolve().parent
ID = re.compile(r'[a-z][a-z0-9_]{0,50}')


def require(test, message):
    if not test:
        raise ValueError(message)


def read_film(path):
    cfg = json.loads(path.read_text(encoding='utf-8'))
    require(isinstance(cfg,dict) and not set(cfg)-{'width','height','fps','seed','samples','shots','audio'},'unknown film field')
    for k in ['width','height','fps','samples','seed']:
        require(type(cfg.get(k)) is int and cfg[k]>=int(k!='seed'),f'invalid {k}')
    require(all(16<=cfg[k]<=8192 and cfg[k]%2==0 for k in ('width','height')),'use even dimensions in 16..8192')
    require(1<=cfg['fps']<=120,'fps must be 1..120')
    require(isinstance(cfg.get('shots'),list) and cfg['shots'],'shots must be a nonempty list')
    base = {k:cfg[k] for k in ('width','height','fps','samples','seed')}
    jobs, start = [],0
    for shot in cfg['shots']:
        require(isinstance(shot,dict) and not set(shot)-{'scene','seconds','params'},'unknown shot field')
        name = shot.get('scene')
        require(isinstance(name,str) and ID.fullmatch(name) and (ROOT/'scenes'/(name+'.py')).is_file(),f'invalid or missing scene {name}')
        require(type(shot.get('seconds')) in (int,float),'seconds must be numeric')
        n = Fraction(str(shot['seconds']))*cfg['fps']
        require(n.denominator==1 and n>=1,'seconds × fps must be a positive integer')
        params=shot.get('params',{})
        require(isinstance(params,dict),'params must be an object')
        jobs.append(dict(base,scene=name,frames=int(n),start=start,seconds=shot['seconds'],params=params))
        start+=int(n)
    if 'audio' in cfg:
        require(isinstance(cfg['audio'],str),'audio must be an asset path')
        a=(ROOT/'assets'/cfg['audio']).resolve()
        require(a.is_relative_to((ROOT/'assets').resolve()) and a.is_file(),'missing audio in assets/')
    return cfg,jobs,start


def version(tool):
    require(shutil.which(tool),f'{tool} missing from PATH')
    return subprocess.check_output([tool, '--version' if tool=='blender' else '-version'],text=True).splitlines()[0]


def fingerprint(cfg,jobs,blender):
    h=hashlib.sha256(json.dumps([cfg,blender],sort_keys=True).encode())
    files=[ROOT/f for f in ['studio.py','render.py','animate.py']]
    files += [ROOT/'scenes'/(j['scene']+'.py') for j in jobs]
    files += [p for p in (ROOT/'assets').rglob('*') if p.is_file()]
    for p in sorted(set(files)):
        h.update(str(p.relative_to(ROOT)).encode())
        with p.open('rb') as f:
            for block in iter(lambda:f.read(1048576),b''):
                h.update(block)
    return h.hexdigest()


def validate(path,cfg,count):
    streams=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))['streams']
    v=next(s for s in streams if s['codec_type']=='video')
    require((v['width'],v['height'],int(v['nb_frames']),Fraction(v['avg_frame_rate']))==
            (cfg['width'],cfg['height'],count,cfg['fps']),'wrong video format or frame count')
    require(abs(float(v['duration'])-count/cfg['fps'])<.01,'wrong duration')
    require(v['codec_name']=='h264' and v['pix_fmt']=='yuv420p','unexpected video codec')
    require(any(s['codec_type']=='audio' for s in streams)==('audio' in cfg),'unexpected audio tracks')
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(path),'-f','null','-'],check=True)
    print('Verified',path,count,'frames')


def execute(args):
    if args.command=='doctor':
        for tool in ('blender','ffmpeg','ffprobe'):
            print(version(tool))
        return
    if args.command=='new':
        require(ID.fullmatch(args.name),'use lowercase letters, digits and underscores')
        scene=ROOT/'scenes'/(args.name+'.py')
        manifest=ROOT/'films'/(args.name+'.json')
        require(not scene.exists() and not manifest.exists(),'name already exists')
        manifest.parent.mkdir(exist_ok=True)
        scene.write_bytes((ROOT/'scenes'/'template.py').read_bytes())
        manifest.write_text(json.dumps(dict(width=640,height=360,fps=24,samples=4,seed=7,
            shots=[dict(scene=args.name,seconds=3,params={})]),indent=2)+'\n',encoding='utf-8')
        print(scene,manifest)
        return
    cfg,jobs,count=read_film(args.film)
    if args.command=='validate':
        print(len(jobs),'shots,',count,'frames')
        return
    out=args.out.resolve()
    movie=out/'film.mp4'
    if args.command=='check':
        validate(movie,cfg,count)
        return
    require(1<=args.threads<=256,'threads must be 1..256')
    blender=version('blender')
    if args.command=='render':
        version('ffmpeg')
        version('ffprobe')
    key=fingerprint(cfg,jobs,blender)
    cache=out/'cache'/key
    cache.mkdir(parents=True,exist_ok=True)
    preview=args.command=='preview'
    for num,ctx in enumerate(jobs,1):
        size=ctx['frames']
        requested=sorted({0,size//2,size-1}) if preview else range(size)
        missing=[]
        for i in requested:
            f=cache/f"{ctx['start']+i:06}.png"
            if not f.is_file() or f.stat().st_size<64 or args.force:
                missing.append(i)
        for offset in range(0,len(missing),500):
            job=dict(ctx=ctx,out=str(cache),indices=missing[offset:offset+500])
            subprocess.run(['blender','-b','--factory-startup','-t',str(args.threads),
                '--python-exit-code','1','-P',str(ROOT/'render.py'),'--',json.dumps(job)],check=True)
        if preview:
            for i in requested:
                shutil.copyfile(cache/f"{ctx['start']+i:06}.png",out/f'shot-{num:02}-{i:06}.png')
    if preview:
        print('Preview:',out)
        return
    cmd=['ffmpeg','-v','error','-y','-framerate',str(cfg['fps']),'-start_number','0','-i',str(cache/'%06d.png')]
    if 'audio' in cfg:
        cmd+=['-i',str(ROOT/'assets'/cfg['audio']),'-af','apad','-c:a','aac','-b:a','192k']
    cmd+=['-t',str(count/cfg['fps']),'-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart']
    with tempfile.TemporaryDirectory(dir=out) as temp:
        target=Path(temp)/'film.mp4'
        subprocess.run(cmd+[str(target)],check=True)
        validate(target,cfg,count)
        target.replace(movie)
    (out/'receipt.json').write_text(json.dumps(dict(film=cfg,blender=blender,cache_key=key,
        sha256=hashlib.sha256(movie.read_bytes()).hexdigest()),indent=2),encoding='utf-8')
    print(movie)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('doctor')
    sub.add_parser('new').add_argument('name')
    for name in ('preview','render','check','validate'):
        p=sub.add_parser(name)
        p.add_argument('film',type=Path)
        if name!='validate':
            p.add_argument('--out',type=Path,required=True)
        if name in ('preview','render'):
            p.add_argument('--threads',type=int,default=8)
            p.add_argument('--force',action='store_true')
    try:
        execute(parser.parse_args())
    except (ValueError,OSError,subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
