
import sys
import os
import unittest

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../src")
    )
)

from project import diode_current, mosfet_current


class TestSemiconductorModelling(unittest.TestCase):

    def test_diode_current(self):
        current = diode_current(
            0.65, 1e-12, 1.5, 300
        )

        self.assertGreater(current, 0)

    def test_diode_zero_voltage(self):
        current = diode_current(
            0, 1e-12, 1.5, 300
        )

        self.assertAlmostEqual(current, 0)

    def test_mosfet_cutoff(self):
        current, region = mosfet_current(
            1, 4, 2, 0.001
        )

        self.assertEqual(current, 0)
        self.assertEqual(region, "Cutoff")

    def test_mosfet_triode(self):
        current, region = mosfet_current(
            5, 1, 2, 0.001
        )

        self.assertGreater(current, 0)
        self.assertEqual(region, "Triode")

    def test_mosfet_saturation(self):
        current, region = mosfet_current(
            5, 4, 2, 0.001
        )

        self.assertGreater(current, 0)
        self.assertEqual(region, "Saturation")


if __name__ == "__main__":
    unittest.main()
