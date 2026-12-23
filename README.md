# Can a phase actuator bias an 80 nm step measurement?

**Predict before running:** if every phase increment is 5° too large, does subtracting two terrace phases cancel the error? This 30–45 minute lab tests that design assumption.

![Recovered height and acceptance sweep, with ground truth](results/sensitivity.png)

**PhD student:** Why does the same actuator error produce different heights as the reference moves?

**Professor:** The four-frame formula assumes exact quarter-cycle steps. Wrong steps distort the inferred phase differently at different points on the fringe. Subtracting two terrace phases therefore leaves an error that depends on reference position.

## Weekly case: Dec 17–23, 2026

A surface-metrology engineer must inspect an 80 nm reflective calibration step without contact. This is a synthetic engineering scenario motivated by [NIST surface-topography metrology](https://www.nist.gov/system/files/documents/calibrations/osa-92.pdf) and [Creath's step-height optical profiler work](https://www.kathycreath.com/resources/pubs/1986_KC_SPIE_vol661p296_step_heights.pdf). It is not a recreation of either instrument.

Acceptance, fixed before simulation: maximum absolute step error ≤2 nm across 721 uniformly spaced reference phases. This is a teaching requirement, not a published instrument specification.

Plausible failures: phase-actuator scale error, vibration between frames, camera saturation, weak fringes, unknown reflection phase on dissimilar materials, and incorrect fringe order. Candidate solutions: calibrate the actuator; fit intensity using measured phase steps; or use a self-calibrating acquisition. Today isolates the first failure.

Three bounded lessons in one repository:
1. Dec 17: quantify phase-step miscalibration (complete).
2. [Calibrated phase-step least-squares recovery](CALIBRATION.md), including calibration error (complete).
3. [Held-out heights and detector noise](NOISE.md) (complete Dec 20); [averaging and acceptance review](ACCEPTANCE.md) completed Dec 21, with fresh-seed verification Dec 22.

**[Weekly investigation released December 23](WEEKLY_REPORT.md):** calibrated fitting plus four independent exposures per phase passes all 20 tested noise batches; repeat correlation removes that margin. The three-lesson case is complete. Next weekly case (December 24–30): AR/VR eyebox, followed by optical classifier robustness. The weekly cadence supersedes older daily-project plans.

## Run and learn

Prerequisites: Python arrays, sine/cosine, and [four-step phase recovery](https://github.com/ahmetalpkilic/four-step-interferometry-learning-lab). The completed [OCT case](https://github.com/ahmetalpkilic/oct-two-reflector-ascan-lab) introduces optical path versus physical distance.

```sh
python3 -m pip install -r requirements.txt
sh run_demo.sh
# Change one knob: actual phase increment error
python3 lab.py --step-error-deg 1 --out results-one-degree
```

Objectives: derive reflective height from phase; measure piston-dependent bias in nm; decide whether commanded phase steps alone meet acceptance. Inspect `results/metrics.json` for numerical output. Zero increment error recovers every tested terrace to <1e-10 nm numerical tolerance; this is not instrument precision. The default 5° error fails the 2 nm requirement.

| Connection | In this experiment |
|---|---|
| Optical design / image formation | Same-material terraces, normal reflection, 632.8 nm monochromatic light |
| Sensor acquisition | Four sequential exposures at nominal 90° increments |
| Processing / inference | Quadrature phase followed by circular terrace difference |
| Mathematical validation | Known 80 nm truth, piston sweep, zero-error and signed-height controls |

## Short derivation and annotated code

For terrace height h, reference phase p, frame j=0…3, and increment error ε,
`I_j = a + b cos(φ + j(π/2 + ε))`, with `φ = p + 4πh/λ`.
Here λ and h are in nm; angles in the calculation are radians. Reflection doubles optical path. With ε=0, `I0−I2=2b cos φ`, `I3−I1=2b sin φ`; hence `atan2(I3−I1,I0−I2)` recovers wrapped φ. Circular terrace subtraction removes piston and gives `h = λ Δφ/(4π)` for the selected unambiguous interval.

Read `recover()` in `lab.py`: broadcast terraces across piston values, acquire four frames, demodulate quadratures, then take the angle of the complex phase difference. No spatial unwrapping is needed for the chosen 80 nm step. Its magnitude must be <λ/4 for this signed principal-difference convention; larger steps require additional information.

Sampling: 721 piston phases over [-π,π), not a continuous worst-case proof. Sensor values are normalized intensity, a=0.5 and b=0.4, with ideal linear response. Two representative terrace pixels stand for uniform regions; no pixel pitch, magnification, edge PSF, exposure dynamics, shot/read noise or quantization is modeled today. There is no lateral resolution claim. Optical material phase and wavelength are assumed known; no drift, vibration or calibration uncertainty is included. Simulated recovery is not calibrated instrument accuracy.

## Exercises

1. Predict and measure worst error at 1°, then decide whether it meets 2 nm.
2. Explain why a common piston offset cancels but a common increment error does not.
3. Replace 80 nm with 40 nm. Does the same actuator specification suffice?
4. Double piston sampling density and measure how much the reported maximum changes.
5. Predict the ambiguity for a 200 nm step before trying it; propose extra acquisition information.

## Sources and attribution

Original implementation; no external code copied. NumPy is the numerical dependency: reviewed upstream HEAD `c2f80613c78e9eb13034d53a3ef332cacc122d3d` on Dec 17; [license text](https://github.com/numpy/numpy/blob/c2f80613c78e9eb13034d53a3ef332cacc122d3d/LICENSE.txt) inspected (BSD-3-Clause). The runtime used NumPy 2.0.2, not upstream HEAD. Matplotlib renders figures. Prior OCT and interferometry projects are conceptual prerequisites, not new lessons duplicated here.
