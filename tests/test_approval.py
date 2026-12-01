import unittest
from runtime.approval import Approval, digest, authorized

class ApprovalTests(unittest.TestCase):
    def test_default_denies(self):
        p={"body":"demo"}
        a=Approval("1","publish","test-account",digest(p),True)
        self.assertFalse(authorized(a,revision="1",action="publish",target="test-account",payload=p))
    def test_exact_approval(self):
        p={"body":"demo"}
        a=Approval("1","publish","test-account",digest(p),True)
        self.assertTrue(authorized(a,revision="1",action="publish",target="test-account",payload=p,production=True))
        self.assertFalse(authorized(a,revision="2",action="publish",target="test-account",payload=p,production=True))
        self.assertFalse(authorized(a,revision="1",action="publish",target="other",payload=p,production=True))
        self.assertFalse(authorized(a,revision="1",action="publish",target="test-account",payload={"body":"changed"},production=True))
    def test_unverified_or_revoked(self):
        p={}
        for a in (Approval("1","publish","x",digest(p),False),Approval("1","publish","x",digest(p),True,True)):
            self.assertFalse(authorized(a,revision="1",action="publish",target="x",payload=p,production=True))
