"""Acceptance sensitivity: equicorrelated repeats, independent pixels/phase steps."""
import json
from pathlib import Path
import numpy as np
from noise import experiment


def mean_sigma(sigma, n, rho):
    if not np.isfinite(sigma) or sigma < 0 or n < 1 or int(n) != n or not 0 <= rho <= 1:
        raise ValueError('Require finite sigma >= 0, integer N >= 1, and 0 <= rho <= 1')
    return sigma*np.sqrt(rho+(1-rho)/n)


def main():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    rows = []
    for rho in (0., .25, .5, 1.):
        for n in (1, 4, 16):
            sigma = mean_sigma(.005, n, rho)
            errors = experiment(sigma)
            rows.append(dict(rho=rho, exposures_per_step=n, sigma=float(sigma),
                             maximum_error_nm=max(r['max_absolute_error_nm'] for r in errors)))
    out = Path('results'); out.mkdir(exist_ok=True)
    (out/'correlation.json').write_text(json.dumps(rows, indent=2)+'\n')
    fig, ax = plt.subplots(figsize=(7, 4), constrained_layout=True)
    for rho in (0., .25, .5, 1.):
        subset = [r for r in rows if r['rho'] == rho]
        ax.plot([r['exposures_per_step'] for r in subset], [r['maximum_error_nm'] for r in subset], 'o-', label=f'Correlation {rho:g}')
    ax.axhline(2, color='red', ls='--', label='Acceptance: 2 nm')
    ax.axhline(0, color='gray', ls=':', label='Ground-truth error: 0 nm')
    ax.set(xlabel='Exposures per phase step N', ylabel='Maximum absolute height error (nm)', title='Averaging sensitivity: held-out truth ±40, ±120 nm')
    ax.set_xticks([1, 4, 16]); ax.legend(fontsize=8)
    fig.savefig(out/'correlation.png', dpi=160); plt.close(fig)
    print(json.dumps(rows, indent=2))

if __name__ == '__main__':
    main()
