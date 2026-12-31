"""Replace this scene freely. No duration or output settings belong here."""
from math import tau, sin
from studio import camera, light, world, box, sphere


def build(ctx):
    world('d1e2ff', .5)
    camera((3,-7,3), (0,0,1), span=5*max(1,ctx.height/ctx.width))
    light((-2,-3,5),(0,0,0),650,3)
    box('Floor',(0,0,-.1),(20,20,.2),'538394')
    ball = sphere('Ball',(0,0,.45),.45,ctx.params.get('color','ffaf51'))

    def frame(t, u):
        # Always compute from absolute time. Preview may skip arbitrary frames.
        ball.location.z = .45 + 1.3*abs(sin(tau*u))
        ball.location.x = 2*u-1
    return frame
