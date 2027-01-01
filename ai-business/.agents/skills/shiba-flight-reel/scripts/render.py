"""Draw the reel. Run from any folder; files are read and written beside this script.
  python3 render.py draft 0 1.2 2.9     half-size stills, ~0.5 s each (for checking)
  python3 render.py stills 2.9          full-size stills
  python3 render.py full 0 150          frames 0-149 -> part000.mp4 (~2.5 s a frame without a GPU)
  python3 render.py join                join the parts, add a.wav -> reel.mp4"""
import sys,os,time,glob,shutil,subprocess
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
m=sys.argv[1]
if m=='join':
    parts=sorted(glob.glob('part[0-9][0-9][0-9].mp4'))
    open('parts.txt','w').write(''.join(f'file {p}\n' for p in parts))
    subprocess.run('ffmpeg -v error -y -f concat -i parts.txt -c copy silent.mp4',shell=True,check=True)
    subprocess.run('ffmpeg -v error -y -i silent.mp4 -i a.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart reel.mp4',shell=True,check=True)
    n=subprocess.run('ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 reel.mp4',shell=True,capture_output=True,text=True).stdout.strip().strip(',')
    print('reel.mp4',n,'frames (expected 360)');sys.exit(0 if n=='360' else 1)
from playwright.sync_api import sync_playwright as P
with P() as p:
    exe=shutil.which('google-chrome') or shutil.which('chromium')
    b=p.chromium.launch(**({'executable_path':exe} if exe else {}),args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files'])
    g=b.new_page(viewport=dict(width=1080,height=1920));g.on('pageerror',lambda e:print('ERR',e))
    g.on('console',lambda c:print('LOG',c.text[:600]) if c.type=='error' else None)
    w,sub=(540,2) if m=='draft' else (1080,5)
    g.goto(f'file://{H}/index.html?w={w}&sub={sub}');g.wait_for_function('window.ok==1',timeout=120000);g.set_default_timeout(120000)
    if m in('draft','stills'):
        for i,t in enumerate(map(float,sys.argv[2:])):
            g.evaluate(f'render({t})');g.screenshot(path=f's{i:02}.jpg',type='jpeg',quality=92);print(f's{i:02}.jpg',t,flush=True)
    else:
        a0,a1=int(sys.argv[2]),int(sys.argv[3]);o=f'part{a0:03}'
        f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -framerate 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 17 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(a0,a1):g.evaluate(f'render({i/30})');f.stdin.write(g.screenshot(type='jpeg',quality=93))
        f.stdin.close();assert f.wait()==0;os.rename(o+'.tmp.mp4',o+'.mp4');print('done',o)
    b.close()
