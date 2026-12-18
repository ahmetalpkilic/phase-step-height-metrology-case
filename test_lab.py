import unittest
import numpy as np
from lab import recover, HEIGHT

class RecoveryTests(unittest.TestCase):
    def test_ideal_across_piston_and_wrap(self):
        for height in [-80, 0, 80, 150]:
            np.testing.assert_allclose(recover(0, height)[1], height, atol=1e-10)
    def test_common_error_does_not_cancel(self):
        self.assertGreater(np.max(np.abs(recover(5)[1]-HEIGHT)), 2)
    def test_increment_error_not_constant_offset(self):
        h = recover(5)[1]
        self.assertGreater(np.ptp(h), 5)
    def test_small_error_improves(self):
        self.assertLess(np.max(np.abs(recover(.1)[1]-HEIGHT)), .2)
if __name__ == '__main__': unittest.main()
