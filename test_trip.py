from trip import changes, corners, evaluate, ramp, thresholds
import unittest, subprocess, sys, pathlib

class Trip(unittest.TestCase):
    def test_kcl(self):
        for rail,v in zip((.1,3.2),thresholds()):
            self.assertAlmostEqual((v-1.65)/10000+(v-rail)/220000,0,places=14)

    def test_memory(self):
        self.assertEqual(list(changes([1.7,1.71,1.65,1.6,1.59],1.6,1.7)),[(1,0),(4,1)])

    def test_corners(self):
        self.assertEqual(len(list(corners(220000))),16)
        for pair in corners(220000):
            self.assertEqual([x for _,x in changes(ramp(),*pair)],[0,1])

    def test_selection(self):
        self.assertTrue(evaluate(220000)[-1])
        for r in (100000,1000000):
            self.assertFalse(evaluate(r)[-1])

    def test_invalid(self):
        for r in (-1,0,float('nan')):
            with self.assertRaises(ValueError):
                thresholds(feedback=r)

    def test_replay(self):
        self.assertEqual(subprocess.check_output([sys.executable,'trip.py'],text=True),
                         pathlib.Path('sweep.csv').read_text())

    def test_ratio_invariance(self):
        for k in (.99,1.01):
            self.assertEqual(thresholds(feed=10000*k,feedback=220000*k),thresholds())

    def test_baseline(self):
        self.assertEqual(len(list(changes(ramp(),1.65,1.65))),78)
