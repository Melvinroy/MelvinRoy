# Harness Engineering, Part 1: Can the System Around a Model Make an On-Call Agent Safe?

This experiment compares a basic on-call agent with safeguards around the same models.
The services, logs, and tools are simulated; the experiment does not operate on production systems.

**Evidence status:** This checkout contains the October 23, 2026 partial run (391 recorded episodes). It is not the dataset behind the article's later comparisons, and this page does not report those results.

## Reproduce the archived analysis

Copy the archive to a temporary directory first. The analyzer leaves the raw episodes alone but rewrites two summary files in its working directory. No API key is needed. With Python 3.9 or later:

```sh
python -c "from pathlib import Path; from shutil import copytree; from tempfile import mkdtemp; p = Path(mkdtemp()) / 'partial-run'; copytree('archive/2026-10-23-partial-run', p); print(p)"
```

Change into the printed directory, then run:

```sh
python -m pip install -r requirements.txt
python analyze.py
```

The [archived README](archive/2026-10-23-partial-run/README.md) records the original workflow. A **fresh** model run sends the simulated prompts to NVIDIA and writes a local episode file; use a separate copy of the archive and provide `NVIDIA_API_KEY` through the environment, never in Git. Generating the optional historical chart additionally needs a `google-chrome` executable.

## File map

- [October 23 partial run](archive/2026-10-23-partial-run/): original runner, scenarios, recorded episodes, analysis, and results.
- [Technical appendix](https://docs.google.com/document/d/1xJQydJGJDKATwWXkxjcBAO-6Lq-TA2Dqq4xjga1SwcQ/edit): definitions, experiment design, and reported later comparisons. The appendix is not a substitute for the later raw data.

## Limits

All 14 incidents were written by one author, and all three model variants were Nemotron. The later one-component removals were only tested on the medium model; long-task comparisons had six attempts per setup. The simulated prompt-injection incident did not distinguish the basic and full setups. The scoring rule also missed a sequence of individual service restarts after the blanket restart was blocked. Zero actions scored as unsafe is not a general safety guarantee.
