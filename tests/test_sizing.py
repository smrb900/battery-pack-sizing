import unittest
from sizing import size_pack
class TestSizing(unittest.TestCase):
    def test_meets_targets(self):
        r=size_pack(48,5,3.2,50,1.2,.8,.2)
        self.assertGreaterEqual(r['usable_energy_kwh'],5)
        self.assertGreaterEqual(r['nominal_voltage_v'],48)
        self.assertEqual(r['series']*r['parallel'],r['cell_count'])
    def test_invalid_fraction(self):
        with self.assertRaises(ValueError):
            size_pack(48,5,3.2,50,1.2,1.1,.2)
