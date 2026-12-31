"""A squash-and-stretch character crosses five floating steps."""
from math import sin, pi, exp
from studio import box, camera, light, world, material, group, sphere, arc


def build(ctx):
    p = ctx.params
    world('ffecd8', .62)
    cam = camera((4, -14, 6.7), (0, 0, 1.45), span=9.45*max(1,ctx.height/ctx.width))
    light((-3, -4, 8), (0,0,1), 1050, 4, 'fff1dc')
    light((4, 2, 6), (0,0,1), 750, 3, 'ffdfcd')
    box('Cyclorama', (0,0,-.45), (100,100,.8), 'e4c4ab')
    colors = ['267577','379994','73b7a6','ef8868','d94c49']
    tops = []
    for j, c in enumerate(colors):
        x, z = (j-2)*1.54, .45+j*.36
        box('Step', (x,0,z*.5), (1.36,1.8,z), c, .105)
        tops.append((x, 0, z))
    root = group('Pip • foot pivot')
    r = .49
    sphere('Body', (0,0,r), r, material(p.get('color','ffb00f'),rough=.28), root)
    for sign in (-1, 1):
        sphere('Eye', (.14+sign*.14,-.428+sign*.05,.54),.053,'29192a',root)
        sphere('Cheek', (.1+sign*.25,-.385+sign*.08,.44),.055,'ff7045',root)
    sprout = group('Leaf pivot',(0,0,.93),root)
    for sign in (-1,1):
        leaf = sphere('Leaf', (sign*.09,0,.12), .16, '39744a', sprout)
        leaf.scale = (.48,.4,1.19)
        leaf.rotation_euler.y = sign*.85

    def frame(t, u):
        phase = max(0,min(4,(u-.075)*4/.85))
        i = min(3,int(phase))
        a = phase-i
        root.location = arc(tops[i], tops[i+1], p.get('jump',1.08), a)
        squash = 1-.21*exp(-(min(a,1-a)*12)**2)+.09*sin(a*pi)**2
        if phase in (0,4):
            squash = 1-.21*exp(-((min(abs(u-.075),abs(u-.925)))*38)**2)
        root.scale = (squash**-.5,squash**-.5,squash)
        sprout.rotation_euler.y = .42*sin(phase*2*pi)
        cam.location.z = 6.7+.15*sin(pi*u)
    return frame
