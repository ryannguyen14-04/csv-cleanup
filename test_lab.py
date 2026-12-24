import unittest
import cleanup


class TestLab(unittest.TestCase):
    def test_merge(self):
        rows, bad = cleanup.merge(['batch1.csv','batch2.csv'])
        self.assertEqual(rows, [('A1',86),('B2',90),('D4',99)])
        self.assertEqual(len(bad), 2)
