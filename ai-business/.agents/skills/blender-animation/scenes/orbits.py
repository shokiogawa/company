"""A brass tabletop orrery with inclined orbits, satellites and an animated camera."""
import bpy
from math import sin, cos, tau
from studio import rod, aim, world, group, sphere, camera, light, material


def build(ctx):
    world('11204c',.5)
    cam = camera((2,-9,5), (0,0,0), lens=45)
    light((-4,-3,6), (0,0,0), 800, 4, 'a6cbff')
    light((3,4,2),(0,0,0),1200,3,'74eaff')
    gold = material('eaa958',metal=.75,rough=.24,glow=.22)
    for j in range(135):
        r = ctx.rng
        sphere('Starlight',(r.uniform(-11,11),r.uniform(5,10),r.uniform(-10,6)),
               r.uniform(.008,.029),material('bddbff',glow=2.4))
    base = group('Tilted ecliptic')
    base.rotation_euler.x=.21
    rod('Plinth',(0,0,-1.64),(0,0,-1.46),1.1,'19315c')
    rod('Band',(0,0,-1.47),(0,0,-1.4),1.05,gold)
    rod('Pedestal',(0,0,-1.4),(0,0,-1.31),.88,'30557a')
    rod('Spindle',(0,0,-1.31),(0,0,0),.075,gold)
    sphere('Sun',(0,0,0),.63,material('ffae42',glow=2.6))
    bpy.ops.object.light_add(type='POINT', location=(0,0,0))
    lamp=bpy.context.object
    lamp.data.energy=350
    lamp.data.color=(1,.56,.19)
    bpy.data.objects['Sun'].visible_shadow=False
    arms=[]
    for i,(radius,planet,color) in enumerate([(1.18,.15,'ef543f'),(1.95,.31,'26cddd'),(2.87,.39,'fd7449')]):
        ring=group('Inclination',parent=base)
        ring.rotation_euler.y=(i-1)*.19
        bpy.ops.mesh.primitive_torus_add(major_radius=radius,minor_radius=.017,major_segments=128,minor_segments=8)
        ob=bpy.context.object
        ob.parent=ring
        ob.data.materials.append(gold)
        arm=group('Arm',parent=ring)
        arms.append(arm)
        body=group('Axis',(radius,0,0),arm)
        sphere('Planet',(0,0,0),planet,material(color,metal=.16,rough=.27),body)
        if i==1:
            moon=group('Lunar orbit',parent=body)
            moon.rotation_euler.x=.47
            sphere('Moon',(.51,0,0),.08,'fff7e1',moon)
        if i==2:
            bpy.ops.mesh.primitive_torus_add(major_radius=.56,minor_radius=.043,major_segments=70)
            sat=bpy.context.object
            sat.parent=body
            sat.rotation_euler.x=.68
            sat.data.materials.append(gold)
    def frame(t,u):
        for i,arm in enumerate(arms):
            arm.rotation_euler.z=(1.9,3.6,-.6)[i]+tau*u*(1.45,.64,.33)[i]*ctx.params.get('speed',1)
        moon.rotation_euler.z=tau*2.7*u
        d=11.25*max(1,ctx.height/ctx.width)
        a=-.19+.48*u
        aim(cam,(d*sin(a),-d*cos(a),d*(.34+.17*u)),(0,0,-.22))
    return frame
