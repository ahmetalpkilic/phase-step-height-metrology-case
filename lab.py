"""Reflective two-terrace phase-step sensitivity; all lengths in nm."""
import argparse
import json
from pathlib import Path
import numpy as np

WAVELENGTH = 632.8
HEIGHT = 80.0

def recover(error_deg, height=HEIGHT):
    piston = np.linspace(-np.pi, np.pi, 721, endpoint=False)
    phase = piston[:, None] + 4*np.pi*np.array([0, height])/WAVELENGTH
    # Four sequential exposures: constant DC and fringe modulation, no clipping.
    steps = np.arange(4)*np.deg2rad(90 + error_deg)
    intensity = 0.5 + 0.4*np.cos(phase[..., None] + steps)
    measured = np.arctan2(intensity[..., 3]-intensity[..., 1],
                          intensity[..., 0]-intensity[..., 2])
    # Circular difference removes common piston; assumes known step < lambda/4.
    difference = np.angle(np.exp(1j*(measured[:, 1]-measured[:, 0])))
    return piston, difference*WAVELENGTH/(4*np.pi)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--step-error-deg', type=float, default=5)
    parser.add_argument('--out', default='results')
    args = parser.parse_args()
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    out = Path(args.out); out.mkdir(exist_ok=True, parents=True)
    p, h = recover(args.step_error_deg)
    errors = np.linspace(-10, 10, 81)
    worst = [float(np.max(np.abs(recover(e)[1]-HEIGHT))) for e in errors]
    report = dict(step_error_deg=args.step_error_deg, truth_nm=HEIGHT,
                  recovered_min_nm=float(h.min()), recovered_max_nm=float(h.max()),
                  worst_error_nm=float(np.max(np.abs(h-HEIGHT))), tolerance_nm=2.0)
    report['passes'] = report['worst_error_nm'] <= report['tolerance_nm']
    (out/'metrics.json').write_text(json.dumps(report, indent=2)+'\n')
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), constrained_layout=True)
    ax[0].plot(np.rad2deg(p), h, label=f'{args.step_error_deg:g} deg increment error')
    ax[0].axhline(HEIGHT, color='black', ls='--', label='Ground truth: 80 nm')
    ax[0].set(xlabel='Reference piston phase (deg)', ylabel='Recovered step (nm)')
    ax[0].legend()
    ax[1].plot(errors, worst, label='Worst across 721 piston phases')
    ax[1].axhline(2, color='red', ls='--', label='Acceptance: 2 nm')
    ax[1].set(xlabel='Increment error (deg)', ylabel='Maximum absolute height error (nm)')
    ax[1].legend(); fig.savefig(out/'sensitivity.png', dpi=160); plt.close(fig)
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
