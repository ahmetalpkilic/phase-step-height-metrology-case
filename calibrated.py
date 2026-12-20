"""Known-step least squares; calibration error is estimated minus actual increment."""
import argparse
import argparse
import json
from pathlib import Path
import numpy as np
from lab import WAVELENGTH, HEIGHT, recover


def calibrated(calibration_error_deg=0., height=HEIGHT, actual_error_deg=5.):
    piston = np.linspace(-np.pi, np.pi, 721, endpoint=False)
    phase = piston[:, None] + 4*np.pi*np.array([0., height])/WAVELENGTH
    actual = np.arange(4)*np.deg2rad(90+actual_error_deg)
    estimated = actual + np.arange(4)*np.deg2rad(calibration_error_deg)
    intensity = .5 + .4*np.cos(phase[..., None]+actual)
    # Fit I = a + c cos(delta) + s sin(delta); s = -b sin(phi).
    design = np.column_stack([np.ones(4), np.cos(estimated), np.sin(estimated)])
    if np.linalg.matrix_rank(design) < 3:
        raise ValueError('Phase steps cannot identify coefficients')
    if np.linalg.matrix_rank(design) < 3:
        raise ValueError("Phase-step design must have rank three")
    coefficients = np.linalg.lstsq(design, intensity.reshape(-1, 4).T, rcond=None)[0]
    fitted = np.arctan2(-coefficients[2], coefficients[1]).reshape(-1, 2)
    height_fit = np.angle(np.exp(1j*(fitted[:, 1]-fitted[:, 0])))*WAVELENGTH/(4*np.pi)
    return piston, height_fit


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--calibration-error-deg", type=float, default=.5)
    parser.add_argument("--out", default="results")
    args = parser.parse_args()
    parser = argparse.ArgumentParser()
    parser.add_argument("--calibration-error-deg", type=float, default=0.5)
    parser.add_argument("--out", default="results")
    args = parser.parse_args()
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    out = Path(args.out); out.mkdir(exist_ok=True, parents=True)
    errors = np.linspace(-2, 2, 81)
    worst = [float(np.max(np.abs(calibrated(e)[1]-HEIGHT))) for e in errors]
    report = {'selected_calibration_error_deg': args.calibration_error_deg,
              'selected_max_error_nm': float(np.max(np.abs(calibrated(args.calibration_error_deg)[1]-HEIGHT))),
              'truth_nm': HEIGHT, 'actual_increment_deg': 95.,
              'exact_calibration_max_error_nm': float(np.max(np.abs(calibrated()[1]-HEIGHT))),
              'plus_one_degree_calibration_max_error_nm': float(np.max(np.abs(calibrated(1)[1]-HEIGHT))),
              'minus_one_degree_calibration_max_error_nm': float(np.max(np.abs(calibrated(-1)[1]-HEIGHT))),
              'calibration_error_deg': errors.tolist(), 'max_error_nm': worst, 'tolerance_nm': 2.}
    (out/'calibrated.json').write_text(json.dumps(report, indent=2)+'\n')
    fig, ax = plt.subplots(1, 2, figsize=(10, 4), constrained_layout=True)
    for label, pair in [('Nominal quadrature', recover(5)), ('Exact measured steps', calibrated()), (f'Calibration {args.calibration_error_deg:g} deg', calibrated(args.calibration_error_deg))]:
        ax[0].plot(np.rad2deg(pair[0]), pair[1], label=label)
    ax[0].axhline(HEIGHT, color='black', ls='--', label='Ground truth: 80 nm')
    ax[0].set(xlabel='Piston phase (deg)', ylabel='Recovered height (nm)'); ax[0].legend(fontsize=8)
    ax[1].plot(errors, worst)
    ax[1].axhline(2, color='red', ls='--', label='Acceptance: 2 nm')
    ax[1].set(xlabel='Estimated minus actual increment (deg)', ylabel='Maximum absolute height error (nm)'); ax[1].legend()
    fig.savefig(out/'calibrated.png', dpi=160); plt.close(fig)
    print({k:v for k,v in report.items() if not isinstance(v, list)})

if __name__ == '__main__':
    main()
