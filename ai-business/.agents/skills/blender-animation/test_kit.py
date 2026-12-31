import json, unittest, tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import animate as kit

class Kit(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root/'scenes').mkdir()
        for f in ('scenes/template.py','studio.py','animate.py','render.py'):
            (self.root/f).write_bytes((kit.ROOT/f).read_bytes())
        context = patch.object(kit,'ROOT',self.root)
        context.start()
        self.addCleanup(context.stop)
        self.args = SimpleNamespace(command='new', name='trial')
        kit.execute(self.args)
        self.path = self.root/'films/trial.json'

    def test_existing(self):
        with self.assertRaises(ValueError):
            kit.execute(self.args)

    def test_invalid(self):
        cfg,_,_ = kit.read_film(self.path)
        for changes in [dict(width=101),dict(shots=[]),dict(audio='../studio.py'),
                        dict(shots=[dict(scene='trial',seconds=.001)])]:
            self.path.write_text(json.dumps(dict(cfg,**changes)))
            with self.assertRaises(ValueError):
                kit.read_film(self.path)

    def test_cache(self):
        cfg,jobs,_ = kit.read_film(self.path)
        a = kit.fingerprint(cfg,jobs,'test')
        (self.root/'scenes/trial.py').write_text('# revised')
        self.assertNotEqual(a,kit.fingerprint(cfg,jobs,'test'))

    def test_sequence(self):
        cfg,_,n = kit.read_film(self.path)
        cfg['shots'] *= 2
        self.path.write_text(json.dumps(cfg))
        _,jobs,count = kit.read_film(self.path)
        self.assertEqual((count,jobs[1]['start']),(2*n,n))
