# Can calibrated phase steps and averaging meet a 2 nm height target?

**Weekly investigation · December 17–23, 2026 · released December 23.**
Predict: will four exposures per phase still pass when repeated frames share noise?

![Four exposures per phase: fresh-batch maximum height errors, signed ground-truth heights, zero-error truth and 2 nm limit](results/seed_check.png)

**PhD student:** Twenty independent-noise batches pass. Have we solved the measurement problem?

**Professor:** We have found a promising acquisition under stated assumptions. Averaging reduces independent fluctuations, but shared fluctuations survive. The green curve fails even with the same number of frames. Before choosing a real camera sequence, measure how much its repeated frames share noise.

## Field problem and decision

A surface-metrology engineer needs noncontact measurement of an 80 nm reflective calibration step. The application is motivated by [NIST surface-topography metrology](https://www.nist.gov/system/files/documents/calibrations/osa-92.pdf) and [optical step-height profiling](https://www.kathycreath.com/resources/pubs/1986_KC_SPIE_vol661p296_step_heights.pdf); the sample and requirement here are synthetic.

The fixed teaching criterion is maximum absolute height error ≤2 nm over the tested reference phases. Keep that maximum criterion when adding noise; a good average or percentile does not replace it. Candidate approaches were commanded quarter-cycle steps, measured-step fitting, and self-calibrating acquisition. The three lessons tested the first two; self-calibration remains untested.

**Best-supported approach:** fit independently calibrated phase steps, then consider four exposures per step only after checking repeat independence and sample stability. This costs 16 frames instead of four at fixed exposure duration. It passes the tested independent-noise batches, not an instrument acceptance certification.

## Evidence through three lessons

![80 nm ground truth and the effect of phase-step calibration error](results/calibrated.png)

**PhD student:** Why does subtracting the terrace phases leave actuator bias?

**Professor:** Incorrect phase steps distort the two terrace phases differently. Their difference cancels a common reference phase, but not that distortion. Supplying measured steps makes the fit match the acquisition more closely.

| Experiment | Observed result | Design implication |
|---|---|---|
| [Nominal four-step recovery](README.md), true increment 95° | 4.397169 nm maximum error for 80 nm truth | Commanded 90° steps fail |
| [Calibrated fit](CALIBRATION.md), supplied increment 95.5° | 0.385645 nm maximum error, noiseless 80 nm | Calibration reduces bias; exact calibration reaches numerical roundoff |
| [Held-out noise](NOISE.md), heights ±40/±120 nm | Single-exposure maximum 2.956334 nm; four independent exposures 1.616576 nm on original seed | Averaging can restore finite-grid acceptance |
| [Fresh-seed verification](ACCEPTANCE.md), four exposures/step | Correlation 0 / 0.25 / 0.5: 20 / 8 / 0 passing batches out of 20 | Modest correlation removes the margin |

The lead figure uses 92,288 recovered heights per batch: four heights × 721 reference phases × 32 trials. Twenty seeds were fixed before evaluation; conditions share seeds for paired comparisons. Maximum-error ranges are 1.443690–1.895147 nm, 1.835275–2.438371 nm and 2.148663–2.873821 nm respectively. Batch pass counts are not per-measurement probabilities or confidence bounds.

## Why it works, and where it stops

At wavelength λ=632.8 nm, normal reflection gives height h=λΔφ/(4π), where Δφ is the circular terrace phase difference in radians. Signed heights must satisfy |h|<λ/4 without extra fringe-order information. Fit each terrace intensity as a+c cos δ+s sin δ using supplied phase steps δ; then φ=atan2(−s,c).

For N exposures with single-frame normalized intensity noise SD σ=0.005 and equal repeat correlation ρ, averaging gives σ_mean²=σ²[ρ+(1−ρ)/N]. The shared component remains as N grows. Calibration error stays fixed at +0.5°, rather than being randomly resampled.

The model assumes linear normalized camera response, same-material terraces, known wavelength and independent noise across pixels and phase steps. It omits photon statistics, clipping, quantization, spatial edge blur, time-dependent vibration and material reflection phase. Correlation is between repeats only. Finite sampled maxima do not bound continuous reference phase or future Gaussian draws. These are simulated recoveries, not instrument accuracy.

## Reproduce and next application

After `python3 -m pip install -r requirements.txt`, run `sh run_demo.sh`. This regenerates every figure and JSON result and runs 13 tests covering recovery, sign conventions, rank failure and repeat-noise variance. Inspect `results/seed_check.json` alongside the lead figure. For a final exercise, change only N in the correlation experiment and explain whether the added acquisition time buys enough margin.

The three-lesson case is complete. Next weekly case, December 24–30: AR/VR pupil position, image visibility and eyebox; then optical classifier robustness. Carry forward the distinction between a simulated design pass and hardware validation.

Original implementation; no upstream code copied or new dependency added. NumPy upstream activity and BSD-3-Clause license were rechecked December 23 at commit `5515fbb2f501cd4874fec539f539813f473d349f` ([license](https://github.com/numpy/numpy/blob/5515fbb2f501cd4874fec539f539813f473d349f/LICENSE.txt)). Existing dependency attribution in README applies.
