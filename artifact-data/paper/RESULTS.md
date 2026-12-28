# The paper's tables, regenerated

Regenerated 2026-10-23 by `eval/artifact/paper_tables.py` from the campaign's per-cell rows. What each column means, and why a cell is not counted: `docs/papers/tacas-27/README.md`.

* GPU **NVIDIA L4**, CPU **Intel(R) Xeon(R) CPU @ 2.20GHz**, engine `libgpap 0.3.0+318406dfa9dc3199`, CMSGen patched (`--nowrite`): **True**
* **142 cells: 141 measured, 1 GPAP could not encode (b19), 0 unsound**
* Every rival ran on the circuit file GPAP encodes from, the ABC-simplified netlist (`variant: abc` on every row).

## Table 1 — GPAP vs CMSGen

Samples per second. The last two columns are the ratios the paper's text quotes.

| Set | Target | T | n | CMSGen | GPAP ss | GPAP e2e | Wins | C=0 | GPAP/CMSGen ss | GPAP/CMSGen e2e |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ISCAS-85 | original | 1 | 10 | 1.78e3 | 2.37e6 | 8.26e5 | 10/10 | 0 | 1,335.2x | 465.1x |
| ISCAS-85 | rare | 1 | 7 | 1.10e4 | 2.65e6 | 6.77e5 | 7/7 | 0 | 240.0x | 61.5x |
| Sequential | original | 25 | 16 | 323 | 2.80e5 | 1.11e5 | 23/23 | 7 | 866.4x | 345.0x |
| Sequential | rare | 25 | 18 | 811 | 6.76e4 | 2.51e4 | 19/22 | 4 | 83.4x | 31.0x |
| Sequential | original | 50 | 15 | 194 | 3.04e5 | 9.56e4 | 25/25 | 10 | 1,570.9x | 494.5x |
| Sequential | rare | 50 | 16 | 369 | 3.16e4 | 1.35e4 | 21/23 | 7 | 85.7x | 36.7x |

Where every instance went, `instances = n + C=0 + G=0 + not counted` (G=0: GPAP emitted nothing):

* ISCAS-85, original, T=1: 11 = 10 + 0 + 0 + 1; not counted: solution space under 1,000 (enumerated, not sampled) `c17`.
* ISCAS-85, rare, T=1: 11 = 7 + 0 + 0 + 4; not counted: free support after propagation (no search) `c432`; solution space under 1,000 (enumerated, not sampled) `c17`, `c1908`, `c6288`.
* Sequential, original, T=25: 30 = 16 + 7 + 0 + 7; not counted: vacuous pin (constant outputs, p_accept 1.0) `b02`, `b05`, `b07`, `b13`, `s526`; proved UNSAT at this depth `b01`; GPAP's encoder or envelope refused `b19`.
* Sequential, rare, T=25: 30 = 18 + 4 + 0 + 8; not counted: vacuous pin (constant outputs, p_accept 1.0) `b02`, `b05`, `b07`, `b19`, `s526`; neither sampler emitted `b15`, `b20`, `b21`.
* Sequential, original, T=50: 30 = 15 + 10 + 0 + 5; not counted: vacuous pin (constant outputs, p_accept 1.0) `b05`, `b07`, `b13`, `s526`; proved UNSAT at this depth `b19`.
* Sequential, rare, T=50: 30 = 16 + 7 + 0 + 7; not counted: vacuous pin (constant outputs, p_accept 1.0) `b05`, `b19`, `s526`; neither sampler emitted `b17`, `b20`, `b22`, `s38584`.

## Table 2 — GPAP vs the GPU samplers

Unique samples per second, the rate the GPU samplers' papers report. The last column is the ratio the paper's text quotes.

| Baseline | Target | T | n | Baseline u/s | GPAP u/s | Wins | Ties | C=0 | Fail | GPAP/rival |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DEMOTIC | original | 1 | 10 | 1.05e6 | 2.37e6 | 8/10 | 1 | 0 | 0 | 2.2x |
| DEMOTIC | rare | 1 | 2 | 2.69 | 2.16e6 | 7/7 | 0 | 5 | 0 | 803,772.1x ⚠n=2 |
| Recurrent-CircuitSAT | original | 25 | 20 | 6.96e3 | 1.30e5 | 16/20 | 0 | 0 | 4 | 18.7x |
| Recurrent-CircuitSAT | rare | 25 | 15 | 496 | 7.28e4 | 18/19 | 0 | 4 | 3 | 146.7x |
| Recurrent-CircuitSAT | original | 50 | 16 | 3.53e4 | 2.84e5 | 13/16 | 1 | 0 | 9 | 8.0x |
| Recurrent-CircuitSAT | rare | 50 | 15 | 692 | 5.86e4 | 16/18 | 1 | 3 | 9 | 84.7x |

Where every cell went, `cells = n + C=0 + G=0 + Fail + not counted` (C=0: the GPU sampler found nothing; G=0: GPAP found nothing):

* DEMOTIC, original, T=1: 11 = 10 + 0 + 0 + 0 + 1; not counted: solution space under 1,000 (enumerated, not sampled) `c17`.
* DEMOTIC, rare, T=1: 11 = 2 + 5 + 0 + 0 + 4; not counted: solution space under 1,000 (enumerated, not sampled) `c17`, `c1908`, `c6288`; free support after propagation (no search) `c432`.
* Recurrent-CircuitSAT, original, T=25: 30 = 20 + 0 + 0 + 4 + 6; Fail (no measurement inside the budget; the reason is per row) `b17`, `b18`, `b19`, `b22`; not counted: vacuous pin (constant outputs, p_accept 1.0) `b02`, `b05`, `b07`, `b13`, `s526`; proved UNSAT at this depth `b01`.
* Recurrent-CircuitSAT, rare, T=25: 30 = 15 + 4 + 0 + 3 + 8; Fail (no measurement inside the budget; the reason is per row) `b17`, `b18`, `b22`; not counted: vacuous pin (constant outputs, p_accept 1.0) `b02`, `b05`, `b07`, `b19`, `s526`; neither tool emitted `b15`, `b20`, `b21`.
* Recurrent-CircuitSAT, original, T=50: 30 = 16 + 0 + 0 + 9 + 5; Fail (no measurement inside the budget; the reason is per row) `b14`, `b15`, `b17`, `b18`, `b20`, `b21`, `b22`, `s35932`, `s38584`; not counted: vacuous pin (constant outputs, p_accept 1.0) `b05`, `b07`, `b13`, `s526`; proved UNSAT at this depth `b19`.
* Recurrent-CircuitSAT, rare, T=50: 30 = 15 + 3 + 0 + 9 + 3; Fail (no measurement inside the budget; the reason is per row) `b14`, `b15`, `b17`, `b18`, `b20`, `b21`, `b22`, `s35932`, `s38584`; not counted: vacuous pin (constant outputs, p_accept 1.0) `b05`, `b19`, `s526`.

## Table 3 — propagation throughput

Implications per second, and per sample, over Table 1's cells. The work ratio is GPAP's implications per sample over CMSGen's; the last column is the rate ratio the paper's text quotes.

| Set | Target | T | n | CMSGen impl/s | GPAP impl/s | CMSGen impl/sample | GPAP impl/sample | Work ratio | GPAP/CMSGen impl/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ISCAS-85 | original | 1 | 10 | 1.56e6 | 1.92e9 | 876 | 811 | 0.93x | 1,237x |
| ISCAS-85 | rare | 1 | 7 | 4.85e6 | 1.59e9 | 440 | 600 | 1.36x | 328x |
| Sequential | original | 25 | 16 | 4.25e6 | 2.27e9 | 13,145 | 8,106 | 0.62x | 534x |
| Sequential | rare | 25 | 18 | 3.93e6 | 2.10e9 | 4,849 | 31,085 | 6.41x | 535x |
| Sequential | original | 50 | 15 | 4.29e6 | 2.20e9 | 22,177 | 7,233 | 0.33x | 512x |
| Sequential | rare | 50 | 16 | 4.01e6 | 2.27e9 | 10,869 | 71,607 | 6.59x | 565x |

## Uniformity — Barbarik

`eps=0.3, eta=1.8, delta=0.1`, 1,836 samples per instance from the sampler under test. 65 of 68 instances are eligible: on 3 the uniform control is itself rejected, so the test cannot speak about them. A separate run, on its own host and instances (`artifact-data/paper/data/barbarik`).

| sampler under test | Accept | Reject | no verdict |
|---|---:|---:|---:|
| `cmsgen` | 65/65 | 0 | 0 |
| `gpap:b8` (GPAP, one configuration) | 65/65 | 0 | 0 |
| `pipe:circuit` (GPAP as shipped) | 65/65 | 0 | 0 |
| `spur(control)` | 65/65 | 0 | 0 |

## Numbers the paper's text quotes

Checked against the PDF by `eval/artifact/check_paper_numbers.py`.

* sample request **50,000** per instance, on both tools
* of the **110** instances where either sampler emits, GPAP filled the whole request on **93**, CMSGen on **44**
* speedup over CMSGen: **83.4x–1,571x** steady state, **31.0x–494x** end to end
* preparation is a median **33–67%** of GPAP's end-to-end wall across the rows
* GPAP's propagation rate spans **1.59e+09–2.27e+09** impl/s, so the slowest row is within **1.43x** of the fastest, and the rate ratio's geomean over the rows is **568x** CMSGen's
