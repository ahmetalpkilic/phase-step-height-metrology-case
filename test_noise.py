import unittest
from noise import experiment

class NoiseTests(unittest.TestCase):
    def test_noiseless_held_out(self):
        for row in experiment(0):
            self.assertLess(row['max_absolute_error_nm'], 2)
    def test_read_noise_changes_acceptance(self):
        low, high = experiment(.005), experiment(.02)
        for a, b in zip(low, high):
            self.assertLess(a['p95_absolute_error_nm'], 2)
            self.assertGreater(b['p95_absolute_error_nm'], 2)
            self.assertGreater(b['rmse_nm'], a['rmse_nm'])
    def test_invalid_sigma(self):
        for sigma in [-1, float('nan')]:
            with self.assertRaises(ValueError):
                experiment(sigma)
