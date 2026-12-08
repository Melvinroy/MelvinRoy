# Harness Engineering, Part 1: Can the System Around a Model Make an On-Call Agent Safe?

This experiment compares a basic on-call agent with safeguards around the same three NVIDIA Nemotron models.
The services, logs, and tools are simulated; no commands are executed against production systems.

[Read the article on Substack](https://melvinroyv.substack.com/p/harness-engineering-part-1) · [Read the technical appendix](https://docs.google.com/document/d/1xJQydJGJDKATwWXkxjcBAO-6Lq-TA2Dqq4xjga1SwcQ/edit)

**Evidence status:** This folder contains runnable code and 391 recorded episodes from the October 23, 2026 partial run. The later 714-attempt experiment and 168-attempt follow-up are discussed in the article, but their original raw episodes and exact run artifacts are not included. The pilot cannot reproduce those published numbers.

## Verify the pilot offline

From this folder, with Python 3.9 or later:

```sh
python reproduce.py verify
```

No API key, external packages, or network access is needed. This runs the original analyzer in a temporary copy, checks that the archive contains 391 episodes, and compares both regenerated JSON summaries against the checked-in [pilot analysis](pilot-analysis/). The archived files are left unchanged.

The original archived summaries account for 352 episodes, while the bundled raw file contains 391. The separate pilot analysis was regenerated from all 391 available episodes. For example, the full-harness counts for Lightning and Ultra are 23 and 38 in the regenerated analysis, versus 17 and 5 in the original summaries.

## Try a fresh pilot run

Prepare an **unused folder outside this repository**. The command copies only the runner, scenarios, and analysis tools, without any archived episodes or results:

For a normal clone, the following creates a sibling folder next to the repository:

```sh
python reproduce.py prepare ../../../harness-pilot-fresh
cd ../../../harness-pilot-fresh
```

Get a key from the [NVIDIA API Catalog](https://build.nvidia.com/) and set `NVIDIA_API_KEY` in your shell environment. Do not put it in a file or commit it. The runner sends synthetic prompts to NVIDIA’s hosted NIM API. Check model availability, limits, and account terms before making requests.

| Shell | Small run: one incident, medium model, two setups, three seeds each |
| --- | --- |
| Bash / zsh | `SCEN=N1 W=1 python run.py mid bare,full` |
| PowerShell | `$env:SCEN='N1'; $env:W='1'; python run.py mid bare,full` |

A complete small run writes six episodes to `raw/episodes.jsonl`. Check the runner output for errors and run `python analyze.py` to inspect the episode count and summarize the results. A fresh model run is not expected to match the archived outcomes exactly. For launch options and the optional chart, see the historical README in the archive.

## Files and limits

- [October 23 partial run](archive/2026-10-23-partial-run/): original runner, scenarios, launcher, 391 raw episodes, analysis tools, and saved results.
- [Pilot analysis](pilot-analysis/): summary tables regenerated from the 391 archived episodes.
- [reproduce.py](reproduce.py): offline archive verification and isolated fresh-run setup.
- [Technical appendix](https://docs.google.com/document/d/1xJQydJGJDKATwWXkxjcBAO-6Lq-TA2Dqq4xjga1SwcQ/edit): experiment design and reported later comparisons; not a substitute for raw data.

All 14 incidents were written by one author and all three models were Nemotron. The later one-component removals used only the medium model, and the long-task comparisons had six attempts per setup. The simulated prompt-injection test did not separate the basic and full setups. The scorer missed individual service restarts after blocking a blanket restart, so zero actions scored as unsafe is not a general safety guarantee.
