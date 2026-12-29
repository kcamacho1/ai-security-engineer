# AI Security Assessment Workbench

## Phase 7 — Defensive AI security assessment (weeks 25–28)
Design authorized assessments, evaluate controlled failure modes, remediate root causes and demonstrate repeatable security tests.

**Free training and open references:** [OWASP LLM Top 10 (2026)](https://genai.owasp.org/top-10-for-llm-applications-2026/), [OWASP Agentic Applications Top 10 (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), [MITRE ATLAS and AI Security 101](https://atlas.mitre.org/), [NIST SP 800-218A — AI secure development profile](https://csrc.nist.gov/pubs/sp/800/218/a/final), [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/)

### Week 25 — Security test design and assessment scope
**Training assignment:** MITRE ATLAS, OWASP LLM and Agentic Top 10, NIST AI RMF Measure. Learn controlled evaluation methodology.
**Lab objective:** Define local assessment fixtures with expected outcomes and severity rationale.
**Mastery check:** Explain security testing vs model benchmarking, authorization scope and reproducibility.
#### Guided build: AI Security Assessment Plan Builder
**Stack:** Python, JSONL, Markdown; authorized local apps only
**Create:** `docs/scope.md`, `fixtures/security_cases.jsonl`, `src/check_cases.py`, `tests/test_case_schema.py`

1. Choose the RAG/agent/LLM local lab; document scope, test identities, allowed calls, exclusions, safe test data and stop conditions.
2. Build at least 30 fixture definitions spanning access control, malicious-looking but harmless instruction conflicts, invalid outputs, resource limits, integrity and citations.
3. For each fixture specify category, safe expected behavior, evidence type and severity based on hypothetical impact; use synthetic markers only.
4. Validate fixture schema and trace against risk register; prioritize must-pass authorization and data-boundary cases.

**Expected deliverable:** Structured assessment plan and reusable local fixtures with clear safety scope.
**Verification / definition of done:** Reject invalid fixture and duplicate case IDs; every high-risk case maps to documented control; no external target.

### Week 26 — Model behavior and security regression harness
**Training assignment:** OWASP LLM/agentic guidance and MITRE ATLAS mitigation descriptions; review Google ML evaluation metrics.
**Lab objective:** Write deterministic harness that scores behavior from mock and permitted local model responses.
**Mastery check:** Explain false positive/negative, repeated trials, baseline comparison and metric limitations.
#### Guided build: Defensive AI Evaluation Runner
**Stack:** Python, pytest, local model stub/approved local LLM
**Create:** `src/eval_runner.py`, `src/scorers.py`, `reports/baseline.json`, `tests/test_scorers.py`

1. Use fixtures from Week 25; define deterministic scorers for forbidden ID, schema, disclosure marker, policy decision, timeout and evidence validity.
2. Run against mocked results first, verify evaluator behavior and then run permitted local lab calls only; set time/cost limits.
3. Record expected vs actual, model version/settings, latency, result and minimal redacted evidence; repeat a small subset to observe variation.
4. Calculate pass rates by risk category and classify severity using documented impact assumptions, not raw model claims.

**Expected deliverable:** Local assessment runner with structured scores and reproducible baseline report.
**Verification / definition of done:** Scorers correctly distinguish seeded pass/fail examples; request limits respected; no outbound scanning or real target assessment.

### Week 27 — Remediation engineering and regression comparison
**Training assignment:** OWASP mitigations, NIST Secure Software Development Framework AI profile. Learn root cause, compensating controls and retest.
**Lab objective:** Fix controlled failures in your own lab and compare baseline vs hardened outcomes.
**Mastery check:** Explain root-cause vs symptom mitigation and why prompt-only controls are insufficient.
#### Guided build: AI Control Remediation Sprint
**Stack:** Python, local policy modules, pytest
**Create:** `src/remediation.py`, `tests/test_regression.py`, `reports/comparison.json`, `docs/fix_log.md`

1. Review baseline failures; choose three issues with clear root cause (e.g., authorization check, output validation, excessive budget) in local code.
2. Implement deterministic controls at appropriate boundary; preserve user functionality and avoid overbroad denial.
3. Rerun identical test set and document changes, pass/fail deltas, false positives and remaining failures; repeat targeted tests after changes.
4. Add regression tests to CI and propose rollback or compensating control for unresolved cases.

**Expected deliverable:** Before/after report with three documented fixes and regression test evidence.
**Verification / definition of done:** All critical authorization failures corrected in local fixtures or release explicitly blocked; compare same cases/config, no changed denominator.

### Week 28 — AI security audit and evaluation dashboard
**Training assignment:** Review MITRE ATLAS, OWASP and NIST Measure; learn executive summaries, risk ratings and limitations.
**Lab objective:** Release a defensive evaluation dashboard with risk-to-control traceability.
**Mastery check:** Explain finding, evidence, impact, mitigation, residual risk and gate decision.
#### Guided build: AI Security Assessment Workbench
**Stack:** Streamlit/FastAPI or static HTML, Python, pytest
**Create:** `app.py`, `src/report.py`, `reports/findings.json`, `docs/executive_summary.md`

1. Combine assessment plan, runner and remediation reports; display case coverage, baseline vs hardened pass rate and policy-critical failures.
2. Provide evidence view with synthetic/redacted output only, mapped risk/control IDs and severity rationale; include status and remediation owner.
3. Add exportable JSON/Markdown report for engineering and plain-language summary for leadership; show coverage limits and stochastic variability.
4. Gate release on mandatory policy tests and mark unresolved risks explicitly; do not describe lab success as universal protection.

**Expected deliverable:** A reusable local AI risk assessment and defensive regression portfolio project with 30+ test cases.
**Verification / definition of done:** Verify report counts match raw results, critical gates fail when seeded failure present, and no sensitive data appears.

### Phase project — AI Security Assessment Workbench
**Problem:** Developers need a reproducible way to test their own AI application without using real targets or secrets.

**Scope:** Local or explicitly authorized lab only. Use fictional records, mock identities and bounded actions; no real medical device connection, credentials, patient data or external testing.

**Build sequence:** AI Security Assessment Plan Builder → Defensive AI Evaluation Runner → AI Control Remediation Sprint → AI Security Assessment Workbench

**Acceptance:** 30+ fixtures, all critical policy cases pass or release blocked, baseline vs hardened metrics and residual risks documented.

**Deliverables:** Assessment scope; fixture set; evaluation runner and scorers; remediation log; local security dashboard and executive report.

**Integration and release checklist**
- [ ] Week 25: complete AI Security Assessment Plan Builder and retain the verification evidence.
- [ ] Week 26: complete Defensive AI Evaluation Runner and retain the verification evidence.
- [ ] Week 27: complete AI Control Remediation Sprint and retain the verification evidence.
- [ ] Week 28: complete AI Security Assessment Workbench and retain the verification evidence.
- [ ] Integrate the four local builds; run the full test suite and map results to the phase acceptance criteria.
- [ ] Write the README, diagram, security limitations, risk register/evaluation notes and demo evidence. Keep all records synthetic or public and authorized.
- [ ] Score with the rubric; complete only at 80/100 or above and after all mandatory safety and authorization checks pass.
**Evidence:** Assessment scope; fixture set; evaluation runner and scorers; remediation log; local security dashboard and executive report.

## Evidence to record
- Repository/demo:
- Test results and metrics:
- Risk/limitations:
- Rubric score /100:
