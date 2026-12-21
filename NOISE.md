# Does calibrated recovery survive camera read noise?

Predict: with the calibration fixed, will doubling camera noise double the height error? This 30–45 minute final lesson tests unseen heights, not another fit to the original 80 nm sample.

![Read-noise sensitivity with labeled ground-truth heights](results/noise.png)

**PhD student:** Can we claim every measurement stays within 2 nm once the 95th percentile passes?

**Professor:** No. A percentile describes most measurements, not all of them. Gaussian noise has unbounded tails. The original maximum-error criterion is retained in the JSON as a finite-sample check; the percentile is an additional diagnostic, not a replacement acceptance rule.

Prerequisites: [calibrated least squares](CALIBRATION.md). Objectives: distinguish bias from random error; validate signed held-out heights; choose a detector-noise budget in normalized intensity and nm.

```sh
sh run_demo.sh
# One design knob: normalized read-noise standard deviation
python3 noise.py --noise-sigma 0.02 --out results-high-noise
```

| Connection | Model |
|---|---|
| Optical design | 632.8 nm light, same-material reflecting terraces |
| Acquisition | Four 95° steps; normalized DC 0.5, modulation 0.4 |
| Inference | Least squares using fixed estimated 95.5° steps |
| Validation | Ground truth −120, −40, 40, 120 nm; no refitting |

Each height uses 721 equally spaced piston phases and 32 independent repeats (23,072 measurements). Seed 20261220 makes the experiment reproducible. `noise.py` constructs noiseless intensity, adds independent Gaussian noise to each frame and terrace, fits cosine/sine coefficients, and converts the circular phase difference to height. Repeats are separate measurements, not averaged exposures.

For coefficients c=b cos φ and s=−b sin φ, φ=atan2(−s,c). Linearization gives dφ=(s dc−c ds)/b². Thus phase noise grows roughly as intensity noise divided by modulation b; reflection gives dh=λ dφ/(4π). Two independent terrace phase errors contribute to the height difference. This predicts an approximately linear noise trend away from phase wrapping, while calibration bias remains at zero noise.

Inspect `results/noise.json`: it records bias, RMSE, 95th-percentile absolute error, observed maximum and fraction within 2 nm. At SD 0.005 every held-out height has a 95th-percentile error below 2 nm; at 0.02 every height exceeds that percentile threshold. Tests enforce both observations and the noiseless maximum bound. Default RMSE is 0.656–0.667 nm, but observed maxima are 2.609–2.956 nm: all four heights fail the original 2 nm maximum-error requirement. Use the actual maxima to assess the original requirement; this sweep does not prove a continuous or probabilistic worst-case guarantee.

Limitations: synthetic independent additive read noise only; no photon statistics, clipping, quantization, correlated drift, spatial averaging, edge PSF or material phase. Camera conversion gain and full-well capacity are unspecified, so normalized noise cannot be translated to electrons or a particular camera specification. Heights remain inside ±λ/4. These are simulated recovery results, not instrument accuracy.

Exercises:
1. Change noise SD to 0.01 and record RMSE in nm for each height.
2. Compare the observed maximum with the 95th percentile. Which satisfies the original requirement?
3. Explain why residual error exists at zero detector noise.
4. Predict the effect of halving fringe modulation; modify it and test the prediction.
5. Repeat with another random seed and explain why a single maximum is unstable.

Original implementation, no new dependencies or copied upstream code. Dependency provenance remains in the README. The three-lesson sequence is complete; uncertainty review and the December 23 weekly synthesis remain pending.
