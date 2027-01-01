# SAT Sampling at Scale via GPU-based Boolean Constraint Propagation: the evaluation

The evaluation of the paper by Alexander Nadel, Yogev Shalmon and Ofer Strichman, accepted as a tool
paper at TACAS 2027: the code that ran it, the measurements, and the scripts that turn them into the
paper's tables.

| | |
|---|---|
| paper | [arXiv:2610.28805](https://arxiv.org/abs/2610.28805); the TACAS 2027 proceedings are not out yet |
| artifact, evaluated by TACAS | [doi.org/10.5281/zenodo.23241912](https://doi.org/10.5281/zenodo.23241912), with a Docker image that has everything installed |
| the tool | [gpap](https://github.com/yogevshalmon/gpap), a library for Boolean constraint propagation on the GPU. The paper's sampler, GPAP-S, is its `gpap sample` command. |

This repository uses gpap **v0.3.1**, the release of the artifact, and holds no copy of it. To use gpap
itself, start from its own repository, which has moved on since.

## Regenerate the paper's tables (no GPU, about a minute)

This needs git and Python 3.10 or later, with its `venv` module (on Ubuntu:
`sudo apt-get install -y git python3-venv`).

```bash
git clone https://github.com/yogevshalmon/gpap-tacas27.git && cd gpap-tacas27
python3 -m venv .venv && . .venv/bin/activate
pip install matplotlib
scripts/install_gpap.sh --no-engine
eval/artifact/reproduce.sh tables --out out
```

It checks the recorded measurements in `artifact-data/paper/data/`, writes the tables to
`out/details/RESULTS.md`, and compares all 163 numbers the paper prints with them.

## Run the comparisons again (NVIDIA GPU)

The Docker image on Zenodo is the shortest way; [its guide](docs/papers/tacas-27/AE_README.md) says what
to run and how to read it. To run from this repository instead, you need:

- an NVIDIA GPU of compute capability 8.0 or newer, with a driver for CUDA 12.8 or later;
- Python 3.10 or later, git, cmake, make and a C++17 compiler (on Ubuntu:
  `sudo apt-get install -y git build-essential cmake zlib1g-dev python3-venv`);
- an internet connection, and about 10 GB of disk.

In the clone:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r eval/artifact/requirements-artifact.txt
scripts/install_gpap.sh                # gpap v0.3.1 and its engine, built for this GPU
eval/artifact/reproduce.sh setup       # the compared samplers, ABC, CMSGen, the large circuits: a few minutes
eval/artifact/reproduce.sh smoke       # 4 of the paper's 142 cells, a few minutes
```

Then run `subset` (66 cells, about 2.5 hours on an NVIDIA L4) or `full` (all 142, about 12 hours) the
same way. Each of the three ends by writing `.experiments/artifact/<gpu>-<step>/SUMMARY.txt`, which should
hold a line that begins with `PASS`, and `ARTIFACT_TIER_COMPLETE`. A stopped step resumes when you run it
again. The engine of gpap v0.3.1 calls itself `libgpap 0.3.0`; that is the right one.

Rates depend on the GPU and the CPU;
[ARTIFACT.md](docs/papers/tacas-27/ARTIFACT.md#re-measuring-on-a-gpu) says what should hold on any
machine, and what a changed verdict means.

## What is where

| path | what |
|---|---|
| [docs/papers/tacas-27/](docs/papers/tacas-27/README.md) | the evaluation explained, its protocol, and the artifact's guides |
| [eval/](eval/README.md) | the code: the compared samplers, the uniformity test, the table generator |
| `artifact-data/` | the recorded measurements and the tables made from them |
| `benchmarks/` | the circuits and formulas |
| [docs/findings/](docs/findings/) | why the evaluation's rules are what they are |
| `tests/` | the evaluation's own tests: `pip install pytest torch python-sat==1.9.dev15`, then `pytest` |

- The code and documents come from gpap's repository, with their history. Issue and pull-request numbers
  in old commits are gpap's.
- `eval/artifact/make_artifact.sh`, `make_image.sh` and `check_image.sh` built the Zenodo archive. They
  pack gpap's source, so they run only inside a gpap checkout at `v0.3.1`; they are kept for the record.
- The branch `newer-gpap` holds the later changes that fit this evaluation to newer gpap releases. The
  paper uses none of them.

## Licence

MIT ([LICENSE](LICENSE)). Benchmarks and quoted upstream code keep their own licences
([THIRD_PARTY.md](THIRD_PARTY.md)).
