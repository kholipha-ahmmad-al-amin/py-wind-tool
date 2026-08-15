import unittest
from src.main import analyze
class TestFunctionalReport(unittest.TestCase):
 def test_report(self):
  r=analyze(); self.assertEqual(r["rows"],5); self.assertGreater(r["total"],0); self.assertGreaterEqual(r["maximum"],r["minimum"])
if __name__=="__main__": unittest.main()
