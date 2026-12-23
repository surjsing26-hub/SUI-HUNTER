import unittest,tempfile,pathlib
import engine
class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.old=engine.DB; engine.DB=pathlib.Path(self.tmp.name)/'test.db'
    def tearDown(self): engine.DB=self.old; self.tmp.cleanup()
    def test_scope(self):
        for url in ['https://example.com','http://localhost','http://127.0.0.1@example.com','http://127.0.0.1:8080']:
            with self.assertRaises(ValueError): engine.audit(url,True)
    def test_consent(self):
        with self.assertRaises(ValueError): engine.audit('http://127.0.0.1')
    def test_import(self):
        f={'title':'test','evidence':'sample'}; r=engine.import_report({'findings':[f,f]}); self.assertEqual(len(r['findings']),1); self.assertEqual(len(engine.history()),1)
