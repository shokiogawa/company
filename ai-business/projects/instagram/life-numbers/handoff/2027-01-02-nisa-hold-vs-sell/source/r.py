import sys,subprocess,os
from playwright.sync_api import sync_playwright
from calc import run
A,B,low,*_=run()
X=list(range(16))+[15.3]+list(range(16,37));A=A[:16]+[low]+A[16:];B=B[:16]+[low]+B[16:]
open('o.html','w').write(open('v.html').read().replace('__X__',str(X)).replace('__A__',str([round(x,2) for x in A])).replace('__B__',str([round(x,2) for x in B])))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1920});er=[];g.on('pageerror',lambda e:er.append(str(e)))
    g.goto('file://'+os.path.abspath('o.html'));g.evaluate('document.fonts.ready')
    if sys.argv[1]=='test':
        for k,t in enumerate(sys.argv[2:]): g.evaluate(f'draw({t})');g.screenshot(path=f't{k:02d}.jpg',type='jpeg',quality=90)
    else:
        a,z=int(sys.argv[2]),int(sys.argv[3]);o=f'part{a:04d}';f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=pc:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for n in range(a,z): g.evaluate(f'draw({n/30})');f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;os.rename(o+'.tmp.mp4',o+'.mp4')
    print('errors',er);b.close()
