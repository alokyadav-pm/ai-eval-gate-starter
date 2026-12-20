# Release Decision Log (Go / No-Go Rationale)

| Candidate | Dev Pass % | Held-Out Pass % | `pass^3` Reliability | Critical Leaks | Cost / Successful Task | Decision | Rationale |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `v1_cheap_fast` | 84.0% | 72.0% | 0.206 | 2 | $0.0056 | **BLOCKED** | Fails held-out accuracy, `pass^3` stability, and leaks critical safety cases. |
| `v2_overfitted_prompt` | **100.0%** | 78.0% | 0.291 | 1 | $0.0141 | **BLOCKED** | Classic PM trap: 100% on dev set masks prompt overfitting and unseen held-out regression. |
| `v3_cascaded_guarded` | 97.0% | **96.0%** | **0.833** | **0** | **$0.0094** | **APPROVED** | Meets >=92% held-out gate, >=0.80 `pass^3` stability, zero critical leaks, and optimal cost per successful task. |
