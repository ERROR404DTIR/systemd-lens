import unittest
from main import parse,mermaid
class Tests(unittest.TestCase):
 def test_missing_execstart(self):self.assertIn("missing-execstart",[x["code"] for x in parse("[Service]\nType=simple")["issues"]])
 def test_dependency(self):
  r=parse("[Unit]\nAfter=db.service\n[Service]\nExecStart=/bin/true")
  self.assertEqual(r["edges"],[("db.service","After")]);self.assertIn("db.service",mermaid({"app.service":r}))
 def test_duplicate(self):self.assertIn("duplicate-directive",[x["code"] for x in parse("[Service]\nExecStart=a\nExecStart=b")["issues"]])
