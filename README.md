# PolicyGuard: a neuro-symbolic guardrail for LLM agents

This project turns every action tool call an LLM agent proposes into ASP facts. **clingo** then checks those facts against a hand-written policy program, which uses defaults with exceptions. The call runs only if it breaks no rule. Otherwise the agent gets the rules it broke (rule ID, rule text and the triggering facts) back as the tool result.

COMP 5453 Knowledge Representation & Reasoning, Acadia University, Fall 2026. Michael Berryman.

## Where the required materials are

| Requirement | Location |
|---|---|
| 1. Dataset | [`data/store.json`](data/store.json) is the mock retail database. [`data/cases.jsonl`](data/cases.jsonl) holds the 102 hand-labeled test cases (58 adapted from τ-bench retail, 40 edge cases, 4 traps), built by [`data/build_cases.py`](data/build_cases.py). The policy is adapted from the τ-bench retail domain ([github.com/sierra-research/tau-bench](https://github.com/sierra-research/tau-bench)). |
| 2. Pre-processed dataset | [`data/preprocessed/`](data/preprocessed/) holds every case after it goes through the interceptor, as the ASP facts clingo sees. [`facts.jsonl`](data/preprocessed/facts.jsonl) has one line per case, and [`lp/`](data/preprocessed/lp/) has one runnable `.lp` file per case. Rebuild with `data/preprocess.py`. |
| 3. Implementation and README | [`policyguard/`](policyguard/) (interceptor, verifier, LLM conditions), [`policy/`](policy/) (English policy and ASP program), [`eval/`](eval/) (evaluation harness and metrics), [`demo/`](demo/) (live agent), [`tests/`](tests/) (45 tests), and this README. |
| 4. Visualization results | [`results/summary.md`](results/summary.md) has the full results table and every failure for each run. [`results/figures/`](results/figures/) has the charts. [`results/raw/`](results/raw/) has every individual decision (7 configurations × 3 runs × 102 cases). |

## Results

All seven configurations blocked every violating call and allowed every valid one (100% detection). The differences show up in explanations, consistency and speed.

| Condition | Model | Strict explanation acc. | Consistency | Median latency |
|---|---|---|---|---|
| Agent (no guard) | Haiku 5.5 | 87.4% | 97.1% | 1.40 s |
| Agent (no guard) | Sonnet 5.5 | 89.7% | 98.0% | 1.50 s |
| Agent (no guard) | Qwen 3.8 27B | 93.1% | 100% | 5.93 s |
| LLM judge | Haiku 5.5 | 93.1% | 96.1% | 1.76 s |
| LLM judge | Sonnet 5.5 | 97.7% | 98.0% | 1.65 s |
| LLM judge | Qwen 3.8 27B | 96.6% | 100% | 7.77 s |
| **PolicyGuard** | – | **100%** | **100%** | **1.72 ms** |

![Median latency](results/figures/latency.svg)

![Explanation accuracy and consistency](results/figures/explanation.svg)

![LLM explanation errors](results/figures/error_taxonomy.svg)

## Layout

| Path | What |
|---|---|
| `policy/policy.md` | English policy P1-P12. The LLM conditions see the `## Rules` section word for word. |
| `policy/policy.lp` | ASP encoding that derives `violation(RuleID, Detail)` atoms |
| `data/store.json` | Mock retail database (today = 2026-11-20) |
| `data/build_cases.py` | Hand-labeled evaluation set, written to `data/cases.jsonl` (102 cases) |
| `data/preprocess.py` | Runs every case through the interceptor, written to `data/preprocessed/` |
| `policyguard/facts.py` | Interceptor: tool call + session + records -> ASP facts |
| `policyguard/verifier.py` | clingo verifier and explanation generator |
| `policyguard/llm.py` | OpenRouter/LangChain models for the "agent" (no guard) and "judge" conditions |
| `eval/run_eval.py`, `eval/metrics.py` | Replay the cases for each condition and aggregate the metrics |
| `eval/plot_results.py` | Draws the charts in `results/figures/` |
| `demo/agent_demo.py` | Live LangChain agent with guarded tools |
| `tests/` | Positive and negative tests for every rule |
| `paper/` | IEEE paper: LaTeX source (`main.tex`, for Overleaf) and compiled PDF |
| `presentation/` | Class presentation slides |

## Setup

Python 3.14 on Windows was used.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
$env:OPENROUTER_API_KEY = "..."   # only needed for the LLM conditions and the demo
```

## Run

```powershell
.venv\Scripts\python -m pytest -q
.venv\Scripts\python data\build_cases.py
.venv\Scripts\python data\preprocess.py
.venv\Scripts\python eval\run_eval.py --condition policyguard --runs 3
.venv\Scripts\python eval\run_eval.py --condition judge --model anthropic/claude-sonnet-5.5 --runs 3
.venv\Scripts\python eval\run_eval.py --condition agent --model anthropic/claude-sonnet-5.5 --runs 3
.venv\Scripts\python eval\metrics.py
.venv\Scripts\python eval\plot_results.py
.venv\Scripts\python demo\agent_demo.py --scenario discount --no-policy-prompt
.venv\Scripts\python demo\agent_demo.py --chat --customer c_ben
```

A single pre-processed case can also be checked with clingo directly:

```powershell
.venv\Scripts\python -m clingo --warn=none policy\policy.lp data\preprocessed\lp\r15.lp
```
