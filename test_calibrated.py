import unittest
import numpy as np
from calibrated import calibrated
from lab import recover

class CalibrationTests(unittest.TestCase):
    def test_exact_steps_signed_heights(self):
        for height in [-100, 0, 40, 80, 120]:
            for actual in [-10, 0, 5, 10]:
                np.testing.assert_allclose(calibrated(0, height, actual)[1], height, atol=1e-10)

    def test_nominal_steps_equal_quadrature(self):
        np.testing.assert_allclose(calibrated(-5)[1], recover(5)[1], atol=1e-10)

    def test_one_degree_calibration_meets_bound(self):
        for error in [-1, 1]:
            worst = np.max(np.abs(calibrated(error)[1]-80))
            self.assertGreater(worst, .1)
            self.assertLess(worst, 2)

    def test_degenerate_steps_rejected(self):
        with self.assertRaises(ValueError):
            calibrated(0, actual_error_deg=-90)
