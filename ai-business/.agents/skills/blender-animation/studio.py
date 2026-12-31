"""Small optional Blender building blocks. Z is up, camera looks at target."""
import bpy
import math
from mathutils import Vector
from functools import lru_cache


def rgb(code):
    if not isinstance(code, str):
        return tuple(code)
    code = code.lstrip('#')
    if len(code) != 6:
        raise ValueError('Use six-digit sRGB colors')
    return tuple(((int(code[i:i+2], 16)/255 + .055)/1.055)**2.4 for i in (0, 2, 4))


@lru_cache(None)
def material(color, metal=0., rough=.42, glow=0.):
    m = bpy.data.materials.new(str(color))
    m.use_nodes = True
    bs = m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value = (*rgb(color), 1)
    bs.inputs['Metallic'].default_value = metal
    bs.inputs['Roughness'].default_value = rough
    if glow:
        bs.inputs['Emission Color'].default_value = (*rgb(color), 1)
        bs.inputs['Emission Strength'].default_value = glow
    return m


def finish(name, mat, parent=None):
    obj = bpy.context.object
    obj.name = name
    obj.parent = parent
    if mat is not None:
        obj.data.materials.append(material(mat) if isinstance(mat, str) else mat)
    return obj


def group(name, at=(0, 0, 0), parent=None):
    bpy.ops.object.empty_add(location=at)
    return finish(name, None, parent)


def box(name, at, size, mat, bevel=0., parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=at)
    obj = finish(name, mat, parent)
    for v in obj.data.vertices:
        for i in range(3):
            v.co[i] *= size[i]
    if bevel:
        mod = obj.modifiers.new('Rounded edges', 'BEVEL')
        mod.width, mod.segments = bevel, 4
        obj.modifiers.new('Normals', 'WEIGHTED_NORMAL')
    return obj


def sphere(name, at, radius, mat, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, radius=radius, location=at)
    obj = finish(name, mat, parent)
    for p in obj.data.polygons:
        p.use_smooth = True
    return obj


def rod(name, a, b, radius, mat, parent=None):
    a, b = Vector(a), Vector(b)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius,
        depth=(b-a).length, location=(a+b)*.5)
    obj = finish(name, mat, parent)
    obj.rotation_euler = (b-a).to_track_quat('Z', 'Y').to_euler()
    return obj


def aim(obj, at, target):
    obj.location = at
    obj.rotation_euler = (Vector(target)-Vector(at)).to_track_quat('-Z','Y').to_euler()
    return obj


def camera(at, target, span=None, lens=48):
    bpy.ops.object.camera_add()
    obj = bpy.context.object
    bpy.context.scene.camera = obj
    obj.data.lens = lens
    if span:
        obj.data.type = 'ORTHO'
        obj.data.ortho_scale = span
    return aim(obj, at, target)


def light(at, target, power, size, color='ffffff'):
    bpy.ops.object.light_add(type='AREA')
    ob = bpy.context.object
    ob.data.energy, ob.data.size, ob.data.color = power, size, rgb(color)
    return aim(ob, at, target)


def world(color, power=.5):
    w = bpy.data.worlds.new('Environment')
    bpy.context.scene.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    bg.inputs[0].default_value = (*rgb(color), 1)
    bg.inputs[1].default_value = power


def smooth(u):
    u = min(1., max(0., u))
    return u*u*(3-2*u)


def arc(a, b, height, u):
    v = Vector(a).lerp(Vector(b), u)
    v.z += 4*height*u*(1-u)
    return v
