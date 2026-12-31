"""Internal Blender worker. One fresh scene per shot, deterministic frame calls."""
from pathlib import Path
from types import SimpleNamespace
import sys, json, random, importlib.util, os
import bpy

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root))
job = json.loads(sys.argv[sys.argv.index('--')+1])
ctx = SimpleNamespace(**job['ctx'])
ctx.rng = random.Random(ctx.seed)
ctx.assets = root / 'assets'
random.seed(ctx.seed)
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.render.engine = 'CYCLES'
s.cycles.device = 'CPU'
s.cycles.samples = ctx.samples
s.cycles.max_bounces = 2
s.cycles.use_denoising = False
s.cycles.use_light_tree = False
s.cycles.seed = ctx.seed % 100000
s.render.use_persistent_data = True
s.render.resolution_percentage = 100
s.render.resolution_x, s.render.resolution_y = ctx.width,ctx.height
s.render.fps, s.frame_end = ctx.fps,ctx.frames
s.render.image_settings.file_format = 'PNG'
s.render.image_settings.color_mode = 'RGB'
s.render.image_settings.compression = 10
s.view_settings.view_transform = 'AgX'
spec = importlib.util.spec_from_file_location('shot',root/'scenes'/(ctx.scene+'.py'))
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
frame = module.build(ctx)
if not s.camera or not callable(frame):
    raise RuntimeError('build(ctx) must set the active camera and return frame(t,u)')
out = Path(job['out'])
for idx in job['indices']:
    s.frame_set(idx+1)
    frame(idx/ctx.fps,idx/max(1,ctx.frames-1))
    bpy.context.view_layer.update()
    dest = out / f'{idx+ctx.start:06}.png'
    tmp = dest.with_suffix('.part.png')
    s.render.filepath = str(tmp)
    bpy.ops.render.render(write_still=True)
    os.replace(tmp,dest)
