# The paper's data: the measurements behind every number in the evaluation

> **Reader:** artifact evaluators and readers of the TACAS 2027 paper — what these files are,
> where they were measured, and how the tables are made from them.

Every number in the paper's evaluation is generated from `data/` by
`eval/artifact/paper_tables.py`. `eval/artifact/reproduce.sh tables` regenerates everything in
this folder from `data/`; [AE_README.md](../../docs/papers/tacas-27/AE_README.md) says how to run it
and what it should print.

## What is here

| file | what it is |
|---|---|
| `data/rivals_demotic_*.json`, `data/rivals_recurrent_*.json` | one row per cell of the six comparison stages, behind Tables 1 to 3 |
| `data/rivals_steps_calibration*.json`, `data/rivals_lr_calibration.json` | the runs that measured each rival's own published settings on this card, behind Table 2's rival configuration |
| `data/barbarik/*.jsonl` | the Barbarik uniformity test, one file per sampler tested, behind Table 4b |
| `data/MANIFEST.sha256` | a hash of every file in `data/`; `tables` checks it before generating anything |
| `RESULTS.md`, `paper_numbers.json`, `PAPER_NUMBERS.txt`, `VERIFICATION.txt` | the tables, the paper's numbers, their check against the PDF, and the publishability gate, as generated when the archive was built |
| `emission_audit.txt` | the audit that no tool was timed while writing samples out, generated on a machine that had the rivals' source |
| `plots/` | the figures; Figure 1 of the paper is `plots/sps_scatter_cmsgen.pdf` |

## Where the data comes from

| data | campaign | where it ran | code |
|---|---|---|---|
| the six stage files | `l4_protocol_20261012`: 142 cells, 2026-10-12/13 | two Colab NVIDIA L4 sessions, Intel Xeon @ 2.20 GHz | tag `paper_campaign_v2_run` (commit `e821180`); every row records the engine build, `libgpap 0.3.0+318406dfa9dc3199` |
| the calibration files | the same campaign's rehearsal, on the same harness and clock | Colab NVIDIA L4 | commit `e695231`, with one added driver option |
| the Barbarik files | `uniformity_20261013`: 68 instances, four samplers | an RTX 4080 Laptop GPU | commit `e821180` |

The campaign follows the paper's protocol (`docs/EVAL_RUNBOOK.md` §0) with three bug fixes:
- **Recurrent-CircuitSAT's copy to the host is deducted.** Its in-loop copy of samples to the
  host is timed and taken out of its rate (`docs/findings/RIVAL_FAIRNESS_FINDINGS.md` §17c).
- **No early give-up.** GPAP spends its whole 60 s budget instead of stopping when it has found
  nothing.
- **Vacuous targets are screened per row** (§17d).

Two shortcuts, both recorded in every row they affect (`README-ARTIFACT.md` explains them):
- **Batch sizes are pinned.** Each rival's batch size, and Recurrent-CircuitSAT's
  `start_point`, are read from `eval/rivals/grants/l4_protocol_20260904.json`. Extracting them
  again from these rows reproduces that file exactly.
- **Failures are carried over.** The 28 recorded failures of a rival to initialize were measured
  on the L4 in September 2026 and not measured again. Each such row says `not_remeasured`, and
  `VERIFICATION.txt` names them.

`docs/papers/tacas-27/README.md` describes the campaign, the earlier campaigns it replaces, and
the rules the tables apply.
