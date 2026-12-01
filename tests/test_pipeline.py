import tempfile
import unittest
from pathlib import Path
from runtime.pipeline import Pipeline

class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.path=Path(self.tmp.name)/"test.sqlite"
        self.p=Pipeline(self.path)
        self.p.add_lead("lead")
    def tearDown(self):
        self.p.close()
        self.tmp.cleanup()
    def prepare(self):
        self.p.record("lead","search",{"source":"synthetic"})
        self.p.record("lead","analitic",{"hypothesis":"menu"})
        return self.p.record("lead","design",{"asset":"A"})
    def test_dependencies_and_approval(self):
        self.assertFalse(self.p.ready("lead","design"))
        rev=self.prepare()
        self.assertFalse(self.p.ready("lead","closer"))
        with self.assertRaises(ValueError):
            self.p.approve_demo("lead",rev)
        self.p.record("lead","sdr",{"interest_confirmed":True})
        self.p.transfer_to_closer("lead")
        self.assertFalse(self.p.ready("lead","sdr"))
        self.assertFalse(self.p.ready("lead","closer"))
        self.p.approve_demo("lead",rev,verified_admin=True)
        self.assertTrue(self.p.ready("lead","closer"))
        self.p.record("lead","design",{"asset":"B"})
        self.assertFalse(self.p.ready("lead","closer"))
    def test_opt_out_and_persistence(self):
        self.prepare()
        self.p.opt_out("lead")
        self.p.close()
        self.p=Pipeline(self.path)
        self.assertFalse(self.p.ready("lead","sdr"))
        self.assertEqual(self.p.output("lead","design")[1]["asset"],"A")
    def test_dedup_and_no_unqualified_transfer(self):
        rev=self.prepare()
        self.assertEqual(self.p.record("lead","design",{"asset":"A"}),rev)
        self.p.record("lead","sdr",{"interest_confirmed":False})
        with self.assertRaises(ValueError):
            self.p.transfer_to_closer("lead")
