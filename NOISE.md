# Does calibrated recovery survive camera noise?

Predict: does reducing phase-step bias guarantee every recovered step lies within 2 nm? This 30–45 minute lesson tests four heights excluded from the 80 nm calibration lesson.

![Noise sensitivity with ground-truth heights](results/noise.png)

**PhD student:** Why is the 95th percentile below 2 nm while some measurements fail?

**Professor:** A percentile describes most measurements, not all of them. Random noise sometimes produces larger errors. Calibration reduces systematic distortion but cannot remove independent camera fluctuations.

Objectives: separate bias from spread; measure error in nm; decide whether the original maximum-error requirement is satisfied. Prerequisites: the README and CALIBRATION.md least-squares lesson.

```sh
sh run_demo.sh
# One design knob: normalized camera read-noise standard deviation
python3 noise.py --sigma .01 --out results-more-noise
```

| Connection | Model |
|---|---|
| Optical design | Same-material reflective terraces, wavelength 632.8 nm |
| Acquisition | Four frames, actual 95° increments, independent additive Gaussian noise |
| Inference | Least-squares fit using 95.5° estimated increments |
| Validation | Held-out signed heights −120, −40, 20, 120 nm and 18,100 trials each |

Let I=a+b cos(phi+delta)+n, with a=0.5, b=0.4 and n of standard deviation sigma in normalized intensity units. Each height uses 181 uniformly spaced piston phases and 100 independent acquisitions per piston. No frame averaging is performed. The seed is 20261220. Heights use h=lambda*Delta(phi)/(4*pi); all truth values are inside the signed unambiguous interval ±158.2 nm.

For ideal quadrature, linearizing atan2 gives single-terrace phase variance approximately sigma²/(2b²). Independent terrace subtraction doubles it, so height standard deviation is approximately lambda*sigma/(4*pi*b), or 0.629 nm at sigma=0.005. The actual nonquadrature fit and residual calibration bias explain deviations from this approximation.

In noise.py, `frames @ pinv(design).T` fits constant, cosine and sine coefficients. `atan2(-s,c)` recovers phase, and the complex exponential wraps the terrace difference. Error is computed against each known height before aggregation.

At sigma=0.005: RMSE is 0.643–0.661 nm, 95th-percentile absolute error 1.253–1.288 nm, and 99.69–99.82% of samples lie within 2 nm. Observed maxima are 2.514–3.091 nm: **the original maximum-error criterion fails**. A percentile is a diagnostic, not a replacement acceptance rule. At sigma=0.02 the 95th percentile rises to about 4.9 nm. These are finite synthetic samples, not tail guarantees or instrument accuracy.

The design implication is to budget detector noise alongside phase calibration; averaging is a candidate for subsequent verification. Gaussian noise is unbounded. No shot noise, clipping, quantization, electrons-per-count conversion, spatial averaging, edge diffraction, vibration, or material phase is modeled. Camera intensity is continuous and normalized; pixel pitch and exposure time are unspecified. This experiment cannot select a real camera or establish traceable uncertainty.

Exercises:
1. Double sigma and compare RMSE with the linearized prediction.
2. Explain why near-zero mean bias does not prove 2 nm accuracy.
3. Change the seed and report the change in observed maximum.
4. Predict how averaging four independent acquisitions changes random spread, then distinguish that from fixed calibration error.

Original code; no additional dependency or external data. Existing pinned NumPy license and application references are in README.md. Weekly synthesis remains scheduled for Dec 23.
