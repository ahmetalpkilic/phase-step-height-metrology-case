# Can averaging meet the 2 nm step-height target?

December 21 daily acceptance review, within the December 17–23 case.
Predict: does averaging four exposures per phase halve all height error?

**PhD student:** If four averages pass, can we certify the instrument?

**Professor:** Independent random intensity noise shrinks with averaging, but calibration error remains. A finite synthetic pass cannot certify all future measurements.

This is a verification extension of [lesson three](NOISE.md), not a new lesson. Keep its optics, four phase steps, signed ground-truth heights ±40 and ±120 nm, 721 piston samples and 32 trials per height fixed. Average N independent exposures at each step before phase fitting. For independent Gaussian read noise the averaged intensity has exactly SD σ/√N; running the existing simulator at this reduced SD is distributionally equivalent to explicit intensity averaging. It does not average recovered wrapped phases.

| Exposures per step N | Effective normalized SD | Largest observed error (nm) | Largest height RMSE (nm) |
|---|---|---|---|
| 1 | 0.005 | 2.956334 | 0.666537 |
| 4 | 0.0025 | 1.616576 | 0.374056 |
| 16 | 0.00125 | 0.944776 | 0.252192 |
| No noise | 0 | 0.275886 | — |

Ground-truth error is zero. Four averages meet the original ≤2 nm maximum criterion on this fixed test grid and seed; one does not. The no-noise row isolates residual calibration error, not an instrument precision floor. Larger test sets can produce larger maxima.

Reproduce from the repository root:

```sh
python3 - <<'PYCODE'
from noise import experiment
for n in (1, 4, 16):
    rows = experiment(.005/n**.5)
    print(n, max(r['max_absolute_error_nm'] for r in rows),
          max(r['rmse_nm'] for r in rows))
PYCODE
```

Design choice: consider four exposures per step (16 frames total instead of four), conditional on a stable sample and independent noise. Acquisition time grows fourfold at fixed exposure time. Do not interpret this as splitting a fixed photon budget into four frames.

For equal pairwise correlation ρ between repeated exposures, Var(mean)=σ²[ρ+(1−ρ)/N]. At ρ=1 averaging removes none of that noise. Correlated drift, actuator movement during repeats, shot noise and camera clipping are untested. Calibration uncertainty is held fixed at +0.5° throughout. The independence assumption must be checked on real camera sequences before selecting N.

Review exercises: (1) change N to 2 and report maximum error in nm; (2) calculate effective SD for N=4 and ρ=0.5; (3) explain why more trials weaken confidence in a maximum-based pass; (4) propose a measured stability check before increasing acquisition time.

Validation: all 11 existing tests pass. This review adds no dependencies or copied implementation; upstream attribution in README remains applicable. Weekly figure-led synthesis is due December 23 and has not been released. Next verification should examine repeat correlation before making the final recommendation.
