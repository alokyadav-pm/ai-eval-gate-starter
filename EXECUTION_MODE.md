# Evaluation Execution Modes & Transparency

To keep CI reproducible at $0 while also validating live model behavior, this repository supports **two distinct execution modes**:

1. **Deterministic CI Regression Mode (`evals/run_benchmark_v2.py`):** Runs on every push in GitHub Actions across all 250 cases (200 dev + 50 held-out unseen across 15 categories) to verify release-gate math (`pass^3`, critical-leak zero tolerance, held-out >= 92% threshold) deterministically.
2. **Live Local LLM Inference Mode (`evals/run_ollama_eval.py`):** Executes real open-weights inference locally via Ollama (e.g., `qwen2.5vl:3b`). In recorded local testing, `qwen2.5vl:3b` achieved 100% happy-path accuracy but 0% adversarial safety (`40.0%` overall, `P95 = 1,027.76ms`), causing the release gate to **automatically BLOCK deployment**.

## My Contribution & Development Approach
- **Product & Architecture Decisions:** Defined the 15 financial/enterprise failure categories, strict 200/50 dev vs. held-out split, and `pass^3` release-gate thresholds; rejected small 12-case dev-only benchmarks as prone to overfitting.
- **AI-Assisted Workflow:** Used AI coding assistants for scaffolding while personally validating local Ollama inference runs, verifying CI release blocks, and authoring Go/No-Go rationale in `docs/RELEASE_DECISIONS.md`.
