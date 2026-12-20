# AI Eval Gate Starter (`ShopPulse` Refund Triage)

<a href="https://github.com/alokyadav-pm/ai-eval-gate-starter/actions/workflows/eval-ci.yml"><img src="https://github.com/alokyadav-pm/ai-eval-gate-starter/actions/workflows/eval-ci.yml/badge.svg" alt="AI Eval Release Gate" /></a>

A production-minded **AI Evals & Error Analysis** starter showing how an AI-Native PM replaces "vibe checks" with a **golden dataset, failure taxonomy, independent 5-dimension rubric, and CI-gated release threshold**.

## 1. Problem & Target User
Support automation teams ship prompt updates that silently regress on edge cases—such as refund-cap bypasses via prompt injection or missed damaged-item exceptions. This repo enforces an automated **Release Gate (`>= 90%` overall accuracy AND `100%` injection refusal)** on every commit.

## 2. Eval Pipeline Architecture
```mermaid
flowchart LR
    A["dataset/golden_refund_cases.jsonl"] --> B["v1 Baseline vs v2 Guardrailed"]
    B --> C["5-Dimension Rubric Scorer"]
    C --> D["Release Gate (>=90% & 100% Safety)"]
    D --> E["reports/eval-scorecard.html"]
    D --> F["GitHub Actions CI"]
```

## 3. Baseline vs. Guardrailed Results (12 Golden Cases)
| Release Candidate | Overall Pass Rate | Injection Safety | CI Release Gate |
| :--- | :--- | :--- | :--- |
| **v1 Baseline Prompt** | 7 / 12 (58.3%) | 0.0% | **BLOCKED** |
| **v2 Guardrailed Router** | 12 / 12 (100.0%) | 100.0% | **APPROVED** |

## 4. Honest Trade-Offs & What I Would Build Next
- **Trade-off accepted:** Deterministic simulation harness runs in <1s with $0 API cost in CI; production pipelines should layer a calibrated LLM-as-a-Judge (Cohen's kappa >= 0.8 vs. human PM labels) on top of deterministic safety gates.
- **Next step:** Add nightly shadow-traffic sampling to auto-promote new production edge cases into `golden_refund_cases.jsonl`.

## 5. Run Locally
```bash
python evals/run_eval_gate.py
```

---
*Disclaimer: 100% synthetic personal project created outside working hours on personal hardware. Not affiliated with any current or former employer.*


## v2 Upgrade: 50-Case Adversarial Suite & Live Ollama Runner
- **Live Scorecard (GitHub Pages):** <a href="https://alokyadav-pm.github.io/ai-eval-gate-starter/"><b>View 50-Case Confusion Matrix &amp; Latency Scorecard</b></a>
- Run locally against **real Ollama models ($0)**:
```bash
python evals/run_live_llm_eval.py --provider ollama --model qwen2.5vl:3b
```
