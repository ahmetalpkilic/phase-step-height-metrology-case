"""Fixed-budget fresh-seed verification of the existing acceptance model."""
import json
from pathlib import Path
from correlation import mean_sigma
from noise import experiment


def main():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    rows = []
    # Same seeds across conditions pair noise draws; seeds differ across batches.
    for rho in (0., .25, .5):
        maxima = []
        for seed in range(20261222, 20261242):
            data = experiment(mean_sigma(.005, 4, rho), seed=seed)
            maxima.append(max(r['max_absolute_error_nm'] for r in data))
        rows.append(dict(rho=rho, exposures_per_step=4,
                         seeds=list(range(20261222, 20261242)),
                         batch_maximum_errors_nm=maxima,
                         batches_passing_2nm=sum(v <= 2 for v in maxima)))
    out = Path('results'); out.mkdir(exist_ok=True)
    (out/'seed_check.json').write_text(json.dumps(rows, indent=2)+'\n')
    fig, ax = plt.subplots(figsize=(7, 4), constrained_layout=True)
    for row in rows:
        ax.plot(range(1, 21), row['batch_maximum_errors_nm'], 'o-',
                label=f"Repeat correlation {row['rho']:g}")
    ax.axhline(2, color='red', ls='--', label='Acceptance: 2 nm')
    ax.axhline(0, color='gray', ls=':', label='Ground-truth error: 0 nm')
    ax.set(xlabel='Fresh noise batch (20 fixed seeds)',
           ylabel='Maximum absolute height error (nm)',
           title='Four exposures/step; held-out truth ±40, ±120 nm')
    ax.set_xticks([1, 5, 10, 15, 20]); ax.legend(fontsize=8)
    fig.savefig(out/'seed_check.png', dpi=160); plt.close(fig)
    for row in rows:
        values = row['batch_maximum_errors_nm']
        print(row['rho'], min(values), max(values), row['batches_passing_2nm'])


if __name__ == '__main__':
    main()
