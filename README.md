# Jefred (yidakaitou)

Self-taught Python developer working on **LLM evaluation and reliability**.

I build small, reproducible experiments that measure where language models fail, and I publish the negative results as well as the positive ones.

Currently a student, learning in public. Open to remote Python / AI evaluation work.

---

## What I work on

Language models are unreliable in ways that a single accuracy number hides. My projects separate the failure modes:

- **Does the model plan correctly, or does it only execute correctly?** — measured separately, and the answer changed when the prompt changed.
- **Can a system tell when its own answer is fabricated?** — three gates compared; self-consistency and self-reported confidence both fail, an external evidence check works.
- **Can an emotional state be coupled into a spiking network?** — the mechanism reproduces, the failure does not, and the README explains why.

---

## Projects

### [research-agent](https://github.com/yidakaitou/research-agent)

A runnable research agent: it takes a goal, gathers web evidence through validated tool calls, and writes a **verified** report — and it survives being killed mid-run.

```
goal → decide → validate → execute → observe → checkpoint → verify
```

- The LLM proposes one JSON action per step; the runtime validates the tool name and argument schema **before** execution. An unknown tool is a hard failure, not a retry.
- Atomic checkpointing writes **intent before execution and result after**, so a crashed run resumes rather than assuming the in-flight step succeeded.
- Crash recovery was tested by killing the process at step 2 and resuming to completion at step 7 — verified, not asserted.
- `verify.py` rejects any report citing a URL the agent never fetched. Provenance is checked outside the model.

`Python` · `DeepSeek API` · `schema validation` · `atomic checkpointing`

---

### [xunshou](https://github.com/yidakaitou/xunshou)

A Windows system that keeps watching CNC machines when nobody is looking at the screen — built for a shop floor, not a demo.

The design goal was not "show data" but **a terminal that cannot be casually closed, that keeps collecting, and that escalates when an alarm is ignored**.

- **Three defenses before trusting a reading**: out-of-range becomes `invalid` (never silently `normal`), state switches only after N consecutive readings, and the same alarm fires at most once per cooldown window.
- **Runs as a Windows service** in the SYSTEM account — invisible in Task Manager, auto-restarts, survives the operator logging out. Written with pure `ctypes`, no `pywin32`.
- **Three-tier exit protection**: minimize to tray (no verification), admin password (local), remote approval code (admin is off-site).
- **Alarm escalation**: 5 minutes unacknowledged → remind, 15 minutes → supervisor. Notification without escalation is not monitoring.
- **Optional LLM assistant** over any OpenAI-compatible endpoint — silent when unconfigured, and restricted to `https://` or `127.0.0.1` so a local Ollama instance works while an SSRF pivot does not.

`Python` · `PySide6` · `SQLite` · `Windows service (ctypes)` · `DPAPI` · `Ollama`

---

### [python-algorithm-evaluation](https://github.com/yidakaitou/python-algorithm-evaluation)

Separates **planning** from **execution** on algorithmic tasks. Three stages (plan → execute → verify), each scored independently.

| Stage | 2 operations | 3 operations |
|---|---|---|
| Plan accuracy | 1.000 | **0.208** |
| Model execution | 1.000 | 0.958 |
| Python execution | 1.000 | 1.000 |

The finding: on three-operation tasks the model **omits the last operation** when serializing a plan, while still executing the same task correctly. The often-assumed "plans well, executes badly" pattern did not reproduce — it reversed.

`Python` · `Ollama / DeepSeek` · `BFS search` · 16 unit tests

---

### [llm-reliability-eval](https://github.com/yidakaitou/llm-reliability-eval)

Benchmarks three defenses against confident fabrication: self-consistency, self-reported confidence, and an external evidence gate.

| Gate | Unknown intercepted | Known wrongly rejected | False writes |
|---|---|---|---|
| Self-consistency | 1.00 | 0.33 | 0 |
| Self-confidence | 0.17 | 0.00 | 5 |
| Evidence gate | 1.00 | 0.17 | 0 |

The finding: self-consistency tracks *variance*, not *correctness*; stated confidence saturates and separates nothing. Also measures abstention with and without an instruction, showing 0.33 → 1.00 is compliance, not capability.

`Python` · `calibration (ECE / Brier)` · 13 unit tests

---

### [spiking-emotion](https://github.com/yidakaitou/spiking-emotion)

Reimplements an emotion-modulated LIF circuit (valence/arousal → firing threshold) without the original 109M model weights.

The mechanism reproduces (negative arousal suppresses firing by 26%); the original's failure (four emotions **not** separable in spike space) does **not** reproduce — because the simplified circuit removes the bottlenecks that caused it.

The README documents the disagreement rather than tuning parameters until the numbers matched.

`Python` · `numpy` · `spiking networks` · 12 unit tests

---

## Tooling

```
Python (primary)          urllib, subprocess, csv, json, pytest
LLM backends              Ollama (local), DeepSeek API
Evaluation                custom harnesses, ablation, calibration metrics
Data                      CSV / Excel cleaning, deterministic pipelines
Git                       version control, GitHub workflow
```

Comfortable reading a paper's mechanism and reimplementing enough of it to test the claim.

---

## How I work

- **Measure, don't assert.** Every project in this profile has a `results/report.md` that is generated by running the code.
- **Publish the failures.** The reversed result in `python-algorithm-evaluation` and the non-reproduced result in `spiking-emotion` are both documented in their READMEs.
- **Separate the stages.** A single score hides which stage failed; I try to isolate plan / execute / verify.
- **Small and runnable** beats large and unverifiable. All three repos run offline with `pytest`.

---

## Contact

- GitHub: [@yidakaitou](https://github.com/yidakaitou)
- Email: *available on request*

---

*This profile is a working document. Projects are added as they finish, not when they look impressive.*
