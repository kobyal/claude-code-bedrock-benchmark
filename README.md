# Claude Code: Bedrock vs Anthropic Direct Benchmark

A reproducible benchmark comparing Claude Code's performance when targeting Amazon Bedrock versus Anthropic's direct API, on identical Sonnet 4.6 model invocations and an identical multi-file refactoring task.

## Background

This benchmark surfaces a measurable, consistent performance gap between Claude Code on Bedrock and Claude Code on Anthropic direct, for the **same model**, **same prompt**, **same machine**, **same Claude Code version**. The gap correlates 1:1 with the number of deferred tools Claude Code registers at session start — Bedrock loads roughly half the tools available on the direct API, which causes the model to take smaller incremental steps and make more API round trips for the same work.

This finding is tracked in GitHub issue [`anthropics/claude-code#51064`](https://github.com/anthropics/claude-code/issues/51064) and in an ongoing private AWS support escalation.

## What's in this repo

| File | Purpose |
|---|---|
| `models.py` | 15 dataclasses with heavy duplication (5 Profile + 5 Record + 5 Item types) — task is to refactor into a base class hierarchy |
| `processors.py` | 8 processor classes with an identical skeleton — task is to refactor into a single base class |
| `utils.py` | Shared helpers with **3 intentional bugs** the model is expected to find and fix |

Total: ~1,560 lines of Python.

### The 3 intentional bugs in `utils.py`

1. `is_valid_email` only checks for `@`, not for a dot in the domain — accepts `alice@localhost`.
2. `parse_amount` strips the currency prefix before stripping whitespace, so `parse_amount(" $100")` raises `ValueError`.
3. `days_between` returns a negative number when called with arguments reversed, even though callers assume non-negative.

## The benchmark prompt

Copy-paste this exactly to Claude Code in each run — do not rephrase:

```
Fix the 3 bugs in utils.py, refactor all the duplicated dataclasses
in models.py into base classes, refactor all the duplicated processor
classes in processors.py into a base class, then write and run tests
for everything.
```

## Prerequisites

1. **Claude Code installed** — `claude --version` (tested with v2.1.81 / current)
2. **AWS CLI** configured with a profile that has Bedrock access (any region with Sonnet 4.6)
3. **An Application Inference Profile (AIP)** wrapping `anthropic.claude-sonnet-4-6` in your AWS account
4. **Anthropic API access** — either an API key or Claude Code OAuth-authenticated

## How to run

Clone this repo to a working directory:

```bash
git clone https://github.com/<owner>/claude-code-bedrock-benchmark.git /tmp/bench-large
cd /tmp/bench-large
```

### Test A — Bedrock

```bash
export CLAUDE_CODE_USE_BEDROCK=1
export AWS_REGION=eu-west-1                           # adjust to your region
export AWS_PROFILE=<your-aws-profile>
export ANTHROPIC_MODEL=<arn-of-your-sonnet-4-6-AIP>   # e.g. arn:aws:bedrock:eu-west-1:ACCT:application-inference-profile/XXXXXX
claude --debug-file /tmp/bench-large-bedrock.log --dangerously-skip-permissions
```

Paste the prompt above, start a stopwatch on Enter, stop when Claude reports completion.

### Test B — Anthropic Direct

Run immediately after Test A to keep network/load conditions comparable. Restore the fixture first (Test A modified the files):

```bash
cd $(mktemp -d) && git clone https://github.com/<owner>/claude-code-bedrock-benchmark.git bench-large && cd bench-large
unset CLAUDE_CODE_USE_BEDROCK AWS_PROFILE ANTHROPIC_MODEL
claude --debug-file /tmp/bench-large-anthropic.log --dangerously-skip-permissions
```

## What to record

For each run:
- Stopwatch time (start on Enter, stop on completion)
- Claude's reported time (`Worked for / Crunched for X` in the CLI output)
- Whether the model completed the task (all tests passing)
- Number of tests written

## After both runs — extract from debug logs

```bash
# Tools available to the model in each run
echo -n "Bedrock tools available:    "
grep -oE "Dynamic tool loading: 0/[0-9]+" /tmp/bench-large-bedrock.log | head -1 | grep -oE "[0-9]+$"
echo -n "Anthropic tools available:  "
grep -oE "Dynamic tool loading: 0/[0-9]+" /tmp/bench-large-anthropic.log | head -1 | grep -oE "[0-9]+$"

# API round-trips (main thread only — excludes session-title generation etc.)
echo -n "Bedrock API round-trips:    "
grep -c '\[API REQUEST\].*source=repl_main_thread' /tmp/bench-large-bedrock.log
echo -n "Anthropic API round-trips:  "
grep -c '\[API REQUEST\].*source=repl_main_thread' /tmp/bench-large-anthropic.log
```

## Reference results

### 2026-04-20 (initial benchmark)

| Metric | Bedrock Sonnet 4.6 | Anthropic Direct Sonnet 4.6 | Ratio |
|---|---|---|---|
| User-perceived time | 5m 36s | 1m 53s | **3.0x** |
| API calls | 46 | 18 | 2.6x |
| Tool calls | 45 | 14 | 3.2x |
| Tools available | 26 | 49 | 0.53x |
| Avg TTFT per call | 2.43s | 1.85s | 1.3x |
| Avg generation speed per call | 5.06s | 5.26s | ~same |

### 2026-05-14 (fresh re-run, on the fixture in this repo)

| Metric | Bedrock Sonnet 4.6 | Anthropic Direct Sonnet 4.6 | Ratio |
|---|---|---|---|
| Time (CLI-reported) | 8m 03s | 5m 16s | **1.53x** |
| API round-trips | 16 | 10 | 1.60x |
| Tools available | 23 | 42 | **0.55x** |
| Tests written | 87 | 119 | — |

Both runs completed the task. Anthropic direct produced ~37% more tests.

## What the data shows

- **Token generation speed per call is identical** between Bedrock and Anthropic direct.
- The gap comes from Claude Code making more API round trips on Bedrock for the same task.
- The number of round trips correlates 1:1 with the number of deferred tools Claude Code registers at session start.
- The **tool-count ratio is stable** at ~0.55 across runs a month apart, even though absolute counts shifted slightly (26 → 23 on Bedrock; 49 → 42 on direct) as Claude Code's tool set evolved.

## Notes

- Variance between runs can be 20–30%. The directional finding (Bedrock slower, more round-trips, fewer tools) reproduces reliably; the exact ratio depends on codebase size, time of day, and run-to-run variance.
- Larger codebases amplify the gap (more refactoring touches → more opportunities for incremental tool use). Smaller codebases compress it.
- This is a Claude Code integration phenomenon, not a Bedrock infrastructure issue — per-call latency and token generation speed are comparable across the two backends. The difference is the *number of calls*, not the speed of each one.

## License

MIT. Provided as-is for reproducibility.
