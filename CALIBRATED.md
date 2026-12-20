# Can measured actuator steps rescue the 80 nm measurement?

Predict: with actual 95° increments, will fitting measured steps remove the piston-dependent bias? What if the calibration is wrong by 1°? Allow 30–45 minutes; prerequisites are lesson one's quadrature derivation and basic linear least squares.

![Measured-step fit and calibration sensitivity; 80 nm ground truth](results/calibrated.png)

**PhD student:** Why does fitting three coefficients fix an incorrect actuator?

**Professor:** The camera still measures a sinusoid. Its samples need not be exactly a quarter-cycle apart if we know where they were taken. Fitting those known positions recovers phase; wrong calibration positions leave a smaller but systematic height error.

Objective and main design choice: use independently measured phase steps instead of commanded steps. Change only the estimated-minus-actual increment error, measure maximum height error in nm, and decide whether calibration meets the fixed 2 nm teaching bound.

```sh
sh run_demo.sh
# One knob: calibration error in degrees
python3 -c 'from calibrated import calibrated; import numpy as np; print(np.max(np.abs(calibrated(1)[1]-80)), "nm")'
```

For frame j, let δ_j denote measured phase step in radians. Expand
`I_j = a + b cos(φ+δ_j) = a + c cos δ_j + s sin δ_j`,
where `c=b cos φ`, `s=−b sin φ`. Solve the four-by-three full-rank system with least squares, then `φ=atan2(−s,c)`. Subtract terrace phases circularly and use `h=λ Δφ/(4π)`; λ=632.8 nm. `calibrated.py` annotates acquisition, design matrix, coefficient fit and signed height recovery. The exact-step fit is overdetermined; rank and conditioning still matter for other acquisition patterns.

| Connection | This lesson |
|---|---|
| Optics / image formation | Same 80 nm reflecting terraces and known wavelength |
| Sensor | Four ideal linear intensity samples; actual increments 95° |
| Inference | Fit sinusoid at independently supplied phase steps |
| Validation | Truth, signed-height controls and equivalence to nominal quadrature |

Results: commanded-step quadrature has 4.397169 nm maximum error. Exact calibration reduces error to numerical roundoff (<1e-10 nm); +1° calibration error gives 0.759513 nm, −1° gives 0.804689 nm. Both sampled cases pass 2 nm. The curve sweeps calibration error from −2° to +2° at 0.05° intervals across 721 piston phases; it is not a continuous bound or probability statement.

Calibration is supplied synthetically, not inferred from the same unknown sample. A real independent actuator measurement would need its own uncertainty budget. Constant intensity offset 0.5 and amplitude 0.4, no noise, clipping, temporal drift, pixel geometry, edge diffraction or material-phase change. Heights use the principal interval |h|<λ/4. These are recovery checks, not instrument accuracy; detector-noise and held-out acceptance experiments follow in lesson three.

Exercises:
1. Compare +0.5° and −0.5° calibration errors in nm.
2. Explain why exact calibration need not imply exact 90° steps.
3. Set calibration error to −5° and explain its equality with lesson one.
4. Derive why the fitted sine coefficient has a minus sign.
5. Propose an independent phase-step calibration and identify a shared systematic error it may miss.

Original code; no new upstream code or dependency. Dependency/license provenance remains in the README. Weekly synthesis remains due Dec 23.
