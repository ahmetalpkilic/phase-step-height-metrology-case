import unittest
import numpy as np
from correlation import mean_sigma

class CorrelationTests(unittest.TestCase):
    def test_limits(self):
        self.assertEqual(mean_sigma(.005, 16, 1), .005)
        self.assertEqual(mean_sigma(.005, 16, 0), .00125)

    def test_explicit_repeats(self):
        rng = np.random.default_rng(42)
        rho = .5
        samples = .005*(np.sqrt(rho)*rng.normal(size=(100000, 1)) + np.sqrt(1-rho)*rng.normal(size=(100000, 4)))
        self.assertAlmostEqual(samples.mean(axis=1).std()/mean_sigma(.005, 4, rho), 1, delta=.01)
