"""Held-out terrace heights with independent Gaussian camera read noise."""
import argparse
import json
from pathlib import Path
import numpy as np
from lab import WAVELENGTH


def experiment(sigma=0.005, seed=20261220):
    if not np.isfinite(sigma) or sigma < 0:
        raise ValueError('Noise standard deviation must be finite and nonnegative')
    rng = np.random.default_rng(seed)
    heights = np.array([-120., -40., 40., 120.])
    piston = np.linspace(-np.pi, np.pi, 721, endpoint=False)
    actual = np.arange(4)*np.deg2rad(95.)
    estimated = np.arange(4)*np.deg2rad(95.5)
    design = np.column_stack([np.ones(4), np.cos(estimated), np.sin(estimated)])
    rows = []
    for height in heights:
        phase = piston[:, None] + 4*np.pi*np.array([0., height])/WAVELENGTH
        # 32 independent repeats, two terrace pixels, four sequential exposures.
        ideal = .5 + .4*np.cos(phase[..., None]+actual)
        samples = ideal + rng.normal(0, sigma, (32, 721, 2, 4))
        coefficients = samples @ np.linalg.pinv(design).T
        fitted = np.arctan2(-coefficients[..., 2], coefficients[..., 1])
        recovered = np.angle(np.exp(1j*(fitted[..., 1]-fitted[..., 0])))*WAVELENGTH/(4*np.pi)
        error = recovered-height
        rows.append(dict(truth_nm=float(height), bias_nm=float(error.mean()),
                         rmse_nm=float(np.sqrt(np.mean(error**2))),
                         p95_absolute_error_nm=float(np.quantile(np.abs(error), .95)),
                         max_absolute_error_nm=float(np.max(np.abs(error))),
                         fraction_within_2nm=float(np.mean(np.abs(error)<=2))))
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--noise-sigma', type=float, default=.005)
    parser.add_argument('--out', default='results')
    args = parser.parse_args()
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    rows = experiment(args.noise_sigma)
    report = dict(seed=20261220, noise_sigma_normalized=args.noise_sigma,
                  actual_increment_deg=95, estimated_increment_deg=95.5,
                  repeats=32, piston_samples=721, results=rows)
    (out/'noise.json').write_text(json.dumps(report, indent=2)+'\n')
    fig, ax = plt.subplots(figsize=(7, 4), constrained_layout=True)
    for sigma in [0., .005, .01, .02]:
        data = experiment(sigma)
        ax.plot([r['truth_nm'] for r in data], [r['p95_absolute_error_nm'] for r in data], 'o-', label=f'Noise SD {sigma:g}')
    ax.axhline(2, color='red', ls='--', label='2 nm reference tolerance')
    ax.set(xlabel='Ground-truth held-out height (nm)', ylabel='95th percentile absolute error (nm)', title='Read noise with +0.5° calibration error')
    ax.legend(); fig.savefig(out/'noise.png', dpi=160); plt.close(fig)
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
