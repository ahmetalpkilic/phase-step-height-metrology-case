# Can measured phase steps rescue the height estimate?

Predict: with a true 95° increment, will a fitted 95.5° increment meet the 2 nm height requirement? Spend 30–45 minutes changing the calibration error knob.

![Calibrated height against ground truth and calibration sensitivity](results/calibrated.png)

**PhD student:** Does fitting more parameters eliminate actuator uncertainty?

**Professor:** Fitting the background and two fringe components removes the bias only when the phase steps supplied to the fit are correct. An independent calibration still has error. The right panel measures its effect on height, so we can choose a calibration requirement.

Objective: distinguish correcting a known actuator error from knowing that error accurately. Prerequisites: lesson one and basic least squares. Run `python3 calibrated.py`; change one knob with `python3 calibrated.py --calibration-error-deg 1 --out results-one-degree`. The full deterministic suite is `sh run_demo.sh`.

| Connection | Lesson two |
|---|---|
| Optical design | Same 80 nm reflective step and 632.8 nm wavelength |
| Acquisition | Four ideal linear exposures, actual increment 95° |
| Processing | Fit measured phase-step basis to each terrace |
| Validation | Compare height with truth over 721 reference phases |

For supplied phase steps δ_j, expand `I_j=a+b cos(φ+δ_j)=a+c cos δ_j+s sin δ_j`, where `c=b cos φ`, `s=−b sin φ`. Solve the four-by-three system for `(a,c,s)` and recover `φ=atan2(−s,c)`. Circular terrace subtraction gives `h=λ Δφ/(4π)`, in nm. See the annotated design matrix and least-squares solve in `calibrated.py`. The basis must have rank three; identical exposures cannot determine phase.

The calibration error is **supplied minus actual increment**, in degrees; frame j therefore has j times this error. Independent calibration is assumed, not estimated from these four frames. Exact calibration should recover truth to <1e−10 nm numerical tolerance; nominal quadrature has 4.3972 nm worst error. Read `results/calibrated.json` for the imperfect-calibration result. The tests also cover signed heights and several true increments.

All sensor, sampling, principal-height-range and material assumptions from lesson one apply. This experiment adds no detector noise, calibration distribution, drift or camera digitization. Numerical exactness is not instrument accuracy. The plotted maximum is sampled, not a continuous worst-case proof. No external code was copied; dependency attribution remains in README.

1. Measure worst error at ±0.5°; is it symmetric?
2. Increase the knob to 3° and decide whether acceptance survives.
3. Test 40 nm and −80 nm steps. Does the same requirement suffice?
4. Explain why all four exposures at one phase cannot recover height.
5. Propose an independent actuator calibration and identify an uncertainty this simulation omits.

Next: held-out heights with detector noise. The weekly synthesis remains due Dec 23.
