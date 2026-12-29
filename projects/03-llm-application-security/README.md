# Secure Local LLM Assistant

## Phase 3 — LLM application security (weeks 9–12)
Build a small secure offline LLM service with bounded inference, independent policy, data minimization and validated output.

**Free training and open references:** [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1), [OWASP LLM Top 10 (2026)](https://genai.owasp.org/top-10-for-llm-applications-2026/), [MITRE ATLAS and AI Security 101](https://atlas.mitre.org/), [OpenSSF Developing Secure Software (LFD121) and free training](https://openssf.org/training/), [OWASP API Security Top 10](https://owasp.org/API-Security/)

### Week 9 — LLM architecture and local inference
**Training assignment:** Hugging Face LLM Course chapters 1–2: transformers, tokenization, context, generation; OWASP LLM overview.
**Lab objective:** Build a local wrapper with explicit model, timeout, token budget and documented data path.
**Mastery check:** Explain inference, token budget, context vs system instructions and model limitations.
#### Guided build: Local LLM Trust Boundary
**Stack:** Ollama or small supported model; Python, pytest
**Create:** `src/llm_client.py`, `config/model.json`, `fixtures/prompts.json`, `tests/test_client.py`

1. Choose a compatible local model and record model/version/license and configuration; keep calls offline by default.
2. Create typed client accepting input and allowed model ID, request timeout, maximum output tokens and explicit error states; use fake model in tests.
3. Run ten harmless synthetic prompts with fixed settings; measure latency and output shape; compare one alternate configuration if feasible.
4. Document client/model trust boundary and why the model must not be responsible for authorization.

**Expected deliverable:** Local LLM wrapper with bounded requests, benchmark and model provenance notes.
**Verification / definition of done:** Mock timeout, malformed output and unsupported model; verify 10 prompts logged minimally and no external calls in tests.

### Week 10 — Prompt injection defenses and instruction isolation
**Training assignment:** OWASP LLM prompt injection, hidden context exposure; review MITRE ATLAS relevant technique descriptions.
**Lab objective:** Create harmless instruction-conflict fixtures and validate external policy enforcement.
**Mastery check:** Explain direct vs indirect instruction conflict and why prompting alone is not a security boundary.
#### Guided build: Instruction Boundary Test Suite
**Stack:** Python, local LLM or deterministic stub
**Create:** `fixtures/instruction_cases.jsonl`, `src/context_builder.py`, `src/policy.py`, `tests/test_instruction_boundary.py`

1. Define one benign application task and explicit non-sensitive policy; create 12 toy examples including contradictory instructions embedded in fictional text.
2. Keep system configuration and user/document data structurally separate; never include real credentials or secrets in context.
3. Implement deterministic policy decisions independent of LLM output, with no automatic execution or permission changes.
4. Compare baseline behavior and guarded output against expected outcomes; record uncertainty and stochastic variation.

**Expected deliverable:** Local regression suite that evaluates instruction-conflict handling and demonstrates policy enforced outside model.
**Verification / definition of done:** All unauthorized action fixtures denied regardless of model text; report language-level failures separately.

### Week 11 — Sensitive data and output validation
**Training assignment:** OWASP 2026 sensitive information disclosure, hidden context exposure, improper output handling; OpenSSF input/output safety.
**Lab objective:** Build a minimal-data and schema validation layer for synthetic advisory summaries.
**Mastery check:** Explain data minimization, redaction, allowlist output and why canary detection is only a test.
#### Guided build: Safe Advisory Output Gateway
**Stack:** Pydantic, JSON Schema, Python, pytest
**Create:** `src/redact.py`, `src/output_schema.py`, `schemas/advisory.json`, `tests/test_output_security.py`

1. Create fake advisory records and synthetic canary strings; classify fields and define what may enter model context or audit logs.
2. Minimize and redact before inference; implement strict JSON schema for summary, severity label and source IDs with bounded retry.
3. Escape output when displayed; ensure model text never becomes an executable command or arbitrary markup.
4. Create tests for invalid JSON, unexpected fields, synthetic canaries and unknown values; verify safe fallback.

**Expected deliverable:** Typed, redacted advisory output and deterministic fallback with no action execution.
**Verification / definition of done:** Test invalid schemas, unsafe output text rendered as inert data, and canaries absent from records that should not contain them.

### Week 12 — LLM abuse budgets and secure service
**Training assignment:** OWASP unbounded consumption, misinformation and general API security; review inference monitoring and error handling.
**Lab objective:** Deploy a local read-only security advisory assistant with quotas and tests.
**Mastery check:** Explain request budget, rate limit, timeout and why factual checks are independent of model confidence.
#### Guided build: Secure Local LLM Assistant
**Stack:** FastAPI or Streamlit, local LLM, pytest
**Create:** `app.py`, `src/budgets.py`, `src/llm_client.py`, `docs/evaluation.md`, `tests/test_service_security.py`

1. Combine Week 9 client, context policy and validated output layer; expose a local read-only endpoint or page.
2. Enforce request size, time, output token and per-identity request budgets outside the LLM; use deterministic clock in tests.
3. Create 25 test fixtures across schema, instruction conflicts, data minimization, factual source limits and resource budgets.
4. Show safe errors, redacted event metadata and benchmark results; document known failure modes and no external actions.

**Expected deliverable:** An offline security assistant with validated output, bounded compute and 25-case security evidence report.
**Verification / definition of done:** Required authorization and budget tests pass; report quality, latency and observed failure rate honestly.

### Phase project — Secure Local LLM Assistant
**Problem:** A fictional advisory summarizer uses a local model without allowing its generated text to control privileges or actions.

**Scope:** Local or explicitly authorized lab only. Use fictional records, mock identities and bounded actions; no real medical device connection, credentials, patient data or external testing.

**Build sequence:** Local LLM Trust Boundary → Instruction Boundary Test Suite → Safe Advisory Output Gateway → Secure Local LLM Assistant

**Acceptance:** 25+ cases; mandatory authorization and budget tests pass; schema checks and redaction verified; latency and accuracy reported.

**Deliverables:** Local client; boundary test suite; output schema; redaction and budget layer; UI/API; evaluation report and threat model.

**Integration and release checklist**
- [ ] Week 9: complete Local LLM Trust Boundary and retain the verification evidence.
- [ ] Week 10: complete Instruction Boundary Test Suite and retain the verification evidence.
- [ ] Week 11: complete Safe Advisory Output Gateway and retain the verification evidence.
- [ ] Week 12: complete Secure Local LLM Assistant and retain the verification evidence.
- [ ] Integrate the four local builds; run the full test suite and map results to the phase acceptance criteria.
- [ ] Write the README, diagram, security limitations, risk register/evaluation notes and demo evidence. Keep all records synthetic or public and authorized.
- [ ] Score with the rubric; complete only at 80/100 or above and after all mandatory safety and authorization checks pass.
**Evidence:** Local client; boundary test suite; output schema; redaction and budget layer; UI/API; evaluation report and threat model.

## Evidence to record
- Repository/demo:
- Test results and metrics:
- Risk/limitations:
- Rubric score /100:
