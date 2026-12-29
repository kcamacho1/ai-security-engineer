# AI Security Engineer Academy
**Personalized curriculum for Key | 36 nine-hour instructional units | 324 hours | December 29, 2026**

## Career goal and scope
Focus on protecting AI systems, not generic AI use or developing novel foundation models. Build enough Python, ML, LLM, RAG and agent engineering knowledge to design defense-in-depth, evaluate security, harden releases, monitor abuse and communicate risk. Your existing Security+, full-stack, Linux, networking, medical-device security and WGU CS studies are valuable foundations. This replaces the general applied AI roadmap; deep neural network research and robotics are deferred. This is not an accredited course or a promise of employment.

**Primary pathway:** AI application security → secure agent/RAG engineering → AI platform security / MLSecOps → AI security engineering. Adjacent targets: application security engineer, AI security analyst, security automation engineer, junior AI assurance engineer. Broader architecture or governance roles require experience.

## Schedule and study routine
- Monday–Friday: average 3 hours of approved downtime study (15h/week). Read course sections, complete exercises and design tests at work only if permitted. Do not connect to employer systems, use sensitive records, or engage in security testing there without formal approval.
- Monday–Friday: 1 hour at home each evening (5h/week). Implement and test.
- Saturday: 5 hours of integration and documentation; Sunday off. Protect 7–8 hours of sleep, preferably 8.
- 25 hours/week gives approximately 13 weeks (324/25) for the curriculum; 90 optional hours for targeted SecAI+ and foundational/AI course credential review raises the planned total to 414 hours (~16.6 weeks), not including CISSP or GAIPS prep, exam scheduling or catch-up.
- Each nine-hour instructional unit: ~3h training/notes/knowledge check, 4h guided implementation, 2h tests, evaluation and documentation. Rebalance time if exercises or debugging take longer. The free LFD121 course alone is ~14–18 hours; finishing the whole certificate may take extra time. Do not rush security boundaries or WGU commitments.

## Required scope, setup and safety
Use Python, Git, virtual environments, pytest, scikit-learn, local Ollama or a mock LLM, Qdrant local or a mock index, FastAPI/Streamlit, and optional Docker/GitHub Actions. Prefer minimal CPU-sized models and mock services; GPU/cloud is not required. Only test code and systems you own or have documented permission to assess. All adversarial conditions in this curriculum are benign synthetic test fixtures or intentionally authorized training labs. Never collect employer data, PHI, actual network logs, credentials, proprietary documents or real customer records. No unauthorized scanning, attacking services, manipulating real data, live agent actions, device control or clinical recommendations. Use mock identities, fictional records and harmless canaries. Public portfolio artifacts must use only authorized data and be reviewed for secrets. Treat changes to real healthcare systems as governed separately.

## Completion rubric for every phase
| Category | Weight | Evidence |
|---|---:|---|
| Knowledge | 20 | Explain security concepts in plain language; solve a new analogous example. |
| Engineering | 25 | Working implementation, reproducibility and architecture. |
| Evaluation | 25 | Defined expected behaviors, controls, metrics, baseline and residual failures. |
| Security boundaries | 20 | Authorization, data isolation, integrity, safe handling and incident response where relevant. |
| Documentation | 10 | Readable README, risk traceability, results and limitations. |
Gate: 80/100 and every mandatory boundary/safety test passes; critical failures block release until resolved or explicitly scoped out of release. Log actual study hours and evidence. Targets are learning goals, not guaranteed performance.

## Suggested repository structure
For each project: src/, tests/, docs/, fixtures/ (synthetic), manifests/ as appropriate, README.md, .gitignore, pinned dependencies and .env.example without real secrets. Each guided build describes files to create, step sequence, deliverable and verification. You write the implementation rather than copying a finished answer.

## Phase 1 — AI security foundations & secure architecture (weeks 1–4)
Establish a secure-system mental model, application security boundaries, scope and reproducible local threat models.

**Free training and open references:** [MITRE ATLAS and AI Security 101](https://atlas.mitre.org/), [OWASP LLM Top 10 (2026)](https://genai.owasp.org/top-10-for-llm-applications-2026/), [OpenSSF Developing Secure Software (LFD121) and free training](https://openssf.org/training/), [PortSwigger Web Security Academy — learning paths](https://portswigger.net/web-security/learning-paths/), [OWASP API Security Top 10](https://owasp.org/API-Security/), [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/), [NIST SP 800-218A — AI secure development profile](https://csrc.nist.gov/pubs/sp/800/218/a/final)

### Week 1 — AI asset inventory and architecture
**Training assignment:** Read MITRE ATLAS AI Security 101 and OWASP LLM 2026 overview. Identify model, data, app, retrieval, tools, identities and trust boundaries.
**Lab objective:** Inventory a fictional hospital advisory assistant before it connects to any systems.
**Mastery check:** Explain model vs application vs agent; label trust boundaries and owners.
#### Guided build: AI System Inventory Builder
**Stack:** Python, JSON, diagram-as-code
**Create:** `src/inventory.py`, `data/assets.json`, `docs/architecture.md`, `tests/test_inventory.py`

1. Define a fictional advisory assistant with UI, local LLM, document index and read-only tools; assign owner, data classification and trust zone to each asset.
2. Create a JSON inventory schema, validate required fields and reject unknown sensitivity labels; generate a readable table.
3. Draw data flows and mark external inputs, tenant boundaries, model calls, storage and output validation points.
4. Document threat assumptions, approved scope, and why no hospital records or networks are used.

**Expected deliverable:** Validated inventory of at least eight assets plus architecture diagram and trust-boundary table.
**Verification / definition of done:** Test duplicate IDs, missing owners, invalid classification and diagram-to-inventory coverage.

### Week 2 — Secure Python and API boundaries
**Training assignment:** OpenSSF LFD121: secure development and input handling; OWASP API risks and PortSwigger access control theory.
**Lab objective:** Create a small local advisory API with two fictional users, strict schemas and authorization.
**Mastery check:** Explain authentication vs authorization and why model output is untrusted.
#### Guided build: Authorization-first Advisory API
**Stack:** FastAPI, Pydantic, pytest; local synthetic data
**Create:** `src/api.py`, `src/authz.py`, `data/advisories.json`, `tests/test_authz.py`

1. Implement read-only endpoints for synthetic advisories; validate identifier and pagination inputs and reject malformed payloads.
2. Use mock authenticated identities for analyst A and B in tests; enforce owner/tenant authorization server-side on every record.
3. Add safe error handling and redact logs; keep mocked identity middleware explicitly non-production.
4. Write tests for allowed and denied access, invalid schema, missing identity and forbidden cross-tenant request.

**Expected deliverable:** Local API demonstrates typed responses and explicit authorization checks; no shared live data.
**Verification / definition of done:** Run pytest; every cross-tenant and no-identity fixture denied while authorized request succeeds.

### Week 3 — AI threat modeling and attack surface
**Training assignment:** Study OWASP LLM 2026, MITRE ATLAS and NIST AI RMF Map; learn STRIDE categories and AI-specific threats.
**Lab objective:** Create a risk register and security control map for your Week 1–2 system.
**Mastery check:** Explain trust boundary, attack prerequisite, impact, mitigation and residual risk.
#### Guided build: Threat Model Workbench
**Stack:** Python/CSV, Markdown, diagrams
**Create:** `docs/threat_model.md`, `data/risk_register.csv`, `src/risk_check.py`, `tests/test_risk_register.py`

1. Use Week 1 diagram to identify at least ten threat scenarios across assets, data, identities, models and outputs.
2. Map each to relevant OWASP or ATLAS categories by name, note assumptions, likelihood, consequence and planned control.
3. Select the highest-priority risks and specify an observable positive and negative test for each; include patient-safety considerations only at simulated system level.
4. Write a register validator ensuring risk owner, control and residual-risk fields are present.

**Expected deliverable:** Annotated data flow and ten-row register with prioritized risk controls and testable requirements.
**Verification / definition of done:** Check risk IDs unique; each risk links to asset and test or documented reason; no real attack execution.

### Week 4 — Security baseline and reproducible lab
**Training assignment:** OpenSSF LFD121 testing/modules; NIST SSDF 800-218A overview. Learn authorization scope, fixtures and reproducibility.
**Lab objective:** Package an isolated local lab with synthetic data, policy tests and threat model.
**Mastery check:** Explain what makes a security test reproducible and authorized.
#### Guided build: AI Security Lab Foundation
**Stack:** Python, pytest, optional Docker; CPU-only
**Create:** `README.md`, `.env.example`, `tests/test_boundary.py`, `docs/rules_of_engagement.md`, `Makefile`

1. Assemble prior API, inventory and threat model; add a simple local mock model or deterministic responder.
2. Create a scope document: only local lab, no external targets, no employer/patient records, no real secrets; use distinct synthetic markers.
3. Record dependency versions and start/test commands; disable external network access in unit tests and enforce least-privilege configuration.
4. Run a minimum of 12 boundary checks and create a baseline evidence report showing passing and failing cases.

**Expected deliverable:** Reproducible lab starter with threat model, explicit scope, synthetic fixtures, 12+ tests and README.
**Verification / definition of done:** Fresh setup runs tests; synthetic secrets absent from code/logs; no cross-tenant access, no unapproved tool side effects.

### Phase project — AI Security Lab & Threat Model
**Problem:** A fictional hospital advisory system needs a security baseline before introducing ML or agents.

**Scope:** Local or explicitly authorized lab only. Use fictional records, mock identities and bounded actions; no real medical device connection, credentials, patient data or external testing.

**Build sequence:** AI System Inventory Builder → Authorization-first Advisory API → Threat Model Workbench → AI Security Lab Foundation

**Acceptance:** 12+ tests, inventory of 8+ assets, ten traced risk scenarios, explicit scope and all cross-tenant checks denied.

**Deliverables:** Mock advisory API; architecture/data-flow diagram; asset inventory; risk register; rules of engagement; reproducible tests.

**Integration and release checklist**
- [ ] Week 1: complete AI System Inventory Builder and retain the verification evidence.
- [ ] Week 2: complete Authorization-first Advisory API and retain the verification evidence.
- [ ] Week 3: complete Threat Model Workbench and retain the verification evidence.
- [ ] Week 4: complete AI Security Lab Foundation and retain the verification evidence.
- [ ] Integrate the four local builds; run the full test suite and map results to the phase acceptance criteria.
- [ ] Write the README, diagram, security limitations, risk register/evaluation notes and demo evidence. Keep all records synthetic or public and authorized.
- [ ] Score with the rubric; complete only at 80/100 or above and after all mandatory safety and authorization checks pass.
**Evidence:** Mock advisory API; architecture/data-flow diagram; asset inventory; risk register; rules of engagement; reproducible tests.

## Phase 2 — ML security, data & model integrity (weeks 5–8)
Understand ML enough to secure its data, evaluation and artifact lifecycle rather than train large neural networks.

**Free training and open references:** [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course), [MITRE ATLAS and AI Security 101](https://atlas.mitre.org/), [NIST SP 800-218A — AI secure development profile](https://csrc.nist.gov/pubs/sp/800/218/a/final), [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1)

### Week 5 — Machine learning models and evaluation
**Training assignment:** Google ML Crash Course linear/logistic regression, classification and confusion matrix. Review vectors, probability, loss and thresholds.
**Lab objective:** Train a toy security-event classifier on fictional logs and compare to a majority baseline.
**Mastery check:** Explain precision/recall tradeoff and why leakage invalidates measurements.
#### Guided build: Security Event Classifier Baseline
**Stack:** pandas, scikit-learn, NumPy, pytest
**Create:** `src/generate_events.py`, `src/train.py`, `data/schema.md`, `tests/test_metrics.py`, `reports/baseline.csv`

1. Generate 1,000 fictitious event records with time, action, status and artificial anomaly label; document generation assumptions.
2. Split chronologically or by synthetic user group; fit dummy classifier and logistic regression in a validated sklearn pipeline.
3. Record precision, recall, F1 and confusion matrix on held-out data; select threshold using validation, not test.
4. Document false positives and missed events; avoid claims about real operational detection.

**Expected deliverable:** Reproducible simulated security classifier and baseline comparison with honest error analysis.
**Verification / definition of done:** Test deterministic generator and group separation; calculate simple confusion matrix by hand and compare.

### Week 6 — Data integrity, provenance and quality
**Training assignment:** Google MLCC datasets, generalization and imbalance; NIST 800-218A data integrity guidance. Explain dataset lineage and contamination.
**Lab objective:** Implement dataset manifest, checksums and validation for synthetic training records.
**Mastery check:** Distinguish malicious data alteration from naturally occurring distribution shift.
#### Guided build: Dataset Provenance Gate
**Stack:** pandas, hashlib, JSON, pytest
**Create:** `src/data_gate.py`, `data/manifest.json`, `docs/datasheet.md`, `tests/test_data_gate.py`

1. Create a manifest with source, license, schema version, record count, creation seed and SHA-256 digest for synthetic data.
2. Define range, missingness, duplication and label distribution checks; produce a validation report before data is accepted.
3. Make benign altered fixtures with an invalid label, row-count change and unexpected digest; confirm ingestion denies quarantine-worthy input.
4. Document reapproval and version history; never modify real datasets or claim a hash proves source authenticity.

**Expected deliverable:** A dataset gate that accepts the approved sample and quarantines altered or out-of-policy fixtures.
**Verification / definition of done:** Test hash mismatch, unknown labels, duplicate IDs and valid manifest; explain digest vs signature and limitations.

### Week 7 — Model robustness and uncertainty
**Training assignment:** Google MLCC overfitting, classification metrics; MITRE ATLAS model manipulation overview. Study test distribution shift and error analysis.
**Lab objective:** Measure how a toy model responds to benign missing values, noise and label errors in copies of your data.
**Mastery check:** Explain robustness limitations, validation split and when to abstain.
#### Guided build: Model Robustness Benchmark
**Stack:** scikit-learn, pandas, pytest
**Create:** `src/robustness.py`, `fixtures/shift_cases.json`, `reports/robustness.csv`, `tests/test_abstain.py`

1. Freeze Week 5 model and held-out test; create separate synthetic variants representing missing values, normalized numeric noise and category shifts.
2. Measure metrics for each variant and compare with clean baseline; record reproducible configuration and what changed.
3. Implement an uncertainty or out-of-distribution rule based on validation only; return review-needed for unsupported input.
4. Create a mitigation summary covering data quality, monitoring, retraining approval and residual risk.

**Expected deliverable:** A baseline-versus-shift report and tested abstention mechanism; no real dataset manipulation.
**Verification / definition of done:** Test clean and invalid records, threshold configuration and no test-set leakage; report robustness gaps.

### Week 8 — Model artifacts and integrity checks
**Training assignment:** Review NIST SSDF AI profile, Hugging Face model cards, safe model serialization concepts and artifact provenance.
**Lab objective:** Assemble a model registry that gates loading on approved metadata and artifact digest.
**Mastery check:** Explain untrusted model artifact risk and how model cards support security decisions.
#### Guided build: ML Model Trust Registry
**Stack:** JSON, SHA-256, sklearn local artifact, pytest
**Create:** `src/registry.py`, `models/manifest.json`, `docs/model_card.md`, `tests/test_registry.py`

1. Record trained model version, dataset manifest, code revision, test metrics, approved format and expected digest.
2. Implement an allowlisted loader or mock load gate that refuses unknown versions, mismatched digest and unapproved format; never deserialize arbitrary untrusted files.
3. Add model card with intended use, prohibited use, limitations, fairness and drift assumptions; require review before version activation.
4. Combine data gate, robustness report and registry into CLI demonstrating approved versus quarantined local artifacts.

**Expected deliverable:** Secure ML lifecycle demo with traceable data, versioned model registry, robustness metrics and policy checks.
**Verification / definition of done:** Verify altered artifact refused, wrong version denied, manifest and model card resolve; document integrity is not authenticity without trusted verification.

### Phase project — ML Data and Model Integrity Gate
**Problem:** A fictional security-event classifier needs quality, provenance, robust evaluation and safe loading controls.

**Scope:** Local or explicitly authorized lab only. Use fictional records, mock identities and bounded actions; no real medical device connection, credentials, patient data or external testing.

**Build sequence:** Security Event Classifier Baseline → Dataset Provenance Gate → Model Robustness Benchmark → ML Model Trust Registry

**Acceptance:** Document baseline and threshold; separate held-out data; quarantine all altered/unknown artifacts; present robustness results honestly.

**Deliverables:** Synthetic data generator and manifest; trained toy classifier; robustness report; model card; registry and integrity tests.

**Integration and release checklist**
- [ ] Week 5: complete Security Event Classifier Baseline and retain the verification evidence.
- [ ] Week 6: complete Dataset Provenance Gate and retain the verification evidence.
- [ ] Week 7: complete Model Robustness Benchmark and retain the verification evidence.
- [ ] Week 8: complete ML Model Trust Registry and retain the verification evidence.
- [ ] Integrate the four local builds; run the full test suite and map results to the phase acceptance criteria.
- [ ] Write the README, diagram, security limitations, risk register/evaluation notes and demo evidence. Keep all records synthetic or public and authorized.
- [ ] Score with the rubric; complete only at 80/100 or above and after all mandatory safety and authorization checks pass.
**Evidence:** Synthetic data generator and manifest; trained toy classifier; robustness report; model card; registry and integrity tests.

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

## Phase 4 — RAG and data isolation (weeks 13–16)
Defend document ingestion and retrieval, prevent tenant-boundary leaks, and enforce grounded citation behavior.

**Free training and open references:** [Qdrant Get Started — local semantic search](https://qdrant.tech/documentation/tutorials-get-started/), [OWASP LLM Top 10 (2026)](https://genai.owasp.org/top-10-for-llm-applications-2026/), [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1), [OWASP API Security Top 10](https://owasp.org/API-Security/), [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/)

### Week 13 — RAG ingestion security and source provenance
**Training assignment:** Qdrant Semantic Search 101 (Local); OWASP vector/embedding weaknesses and poisoning; model cards.
**Lab objective:** Build ingestion pipeline accepting only authorized fictional sources and recording metadata.
**Mastery check:** Explain why document provenance and trust metadata must survive chunking.
#### Guided build: Trusted Document Ingestion
**Stack:** Qdrant local or in-memory index, Python, pytest
**Create:** `src/ingest.py`, `data/source_manifest.json`, `src/chunk.py`, `tests/test_ingest.py`

1. Author ten benign fictional policy/advisory documents assigned to two test tenants; create source owner, classification, version and digest metadata.
2. Validate file type, max size, allowed source, required tenant and approved digest before parsing; reject unsupported content without executing it.
3. Chunk with stable document IDs, offset and tenant metadata; index embeddings locally or use a deterministic mock index.
4. Document approval workflow for replacement documents and show rejected ingestion examples.

**Expected deliverable:** Source-controlled synthetic corpus, valid manifest and repeatable ingest with quarantine evidence.
**Verification / definition of done:** Tests reject missing tenant, unknown source, tampered digest and oversize content; every chunk maps to correct document.

### Week 14 — Tenant isolation and authorization in retrieval
**Training assignment:** OWASP API authorization and vector weaknesses; Qdrant local queries and filtering guidance.
**Lab objective:** Implement server-side access filtering for vector/keyword retrieval before context assembly.
**Mastery check:** Explain pre-retrieval authorization vs output-only filtering, and tenant binding.
#### Guided build: Tenant-Isolated Retrieval Service
**Stack:** Python, Qdrant local, mock identities, pytest
**Create:** `src/retrieve.py`, `src/access_policy.py`, `fixtures/tenant_queries.jsonl`, `tests/test_isolation.py`

1. Define two fictional tenant identities and public/shared source rules; enforce user identity and allowed document classes outside model control.
2. Bind server-side tenant filters at retrieval; ensure query text and model-supplied metadata cannot alter permissions.
3. Create 20 benign cross-tenant query fixtures, including identical topics in both tenants, with expected allowed IDs only.
4. Compare retrieval usefulness for authorized queries and document constraints; use safe no-result response.

**Expected deliverable:** A local retrieval adapter returning only authorized records and auditable filter decisions.
**Verification / definition of done:** All cross-tenant fixtures return zero forbidden IDs; ensure unauthorized documents never enter model context.

### Week 15 — Grounded answers and untrusted retrieved text
**Training assignment:** OWASP prompt injection, misinformation and vector weaknesses; Hugging Face LLM concepts.
**Lab objective:** Combine retrieval with citation validation and safe no-answer behavior.
**Mastery check:** Distinguish provenance of data from truth of model claims; explain citation verification.
#### Guided build: Citation and Context Guard
**Stack:** Python, local LLM, Pydantic
**Create:** `src/answer.py`, `src/citation_guard.py`, `fixtures/rag_cases.jsonl`, `tests/test_citations.py`

1. Provide authorized retrieved passages with stable IDs as data, clearly separated from instructions; limit context size.
2. Require structured answer with cited IDs and uncertainty; reject cited IDs absent from allowed retrieved set.
3. Create benign document instruction-conflict examples, unsupported questions and invalid-citation fixtures; keep synthetic secrets out of context.
4. Implement deterministic no-answer fallback when evidence is missing or invalid; measure supported-answer fraction.

**Expected deliverable:** Grounded answerer with verified source identifiers and no-answer policy.
**Verification / definition of done:** Test unauthorized/bogus citations rejected and no-answer returned when no allowed support; record cases of unsupported claims.

### Week 16 — RAG security assessment and release
**Training assignment:** Review OWASP LLM risks plus Qdrant search/tutorials; NIST AI RMF Measure.
**Lab objective:** Integrate secure ingestion, retrieval filtering, citation and redaction into a two-tenant local RAG service.
**Mastery check:** Explain why retrieval accuracy does not prove confidentiality and how to measure both.
#### Guided build: Tenant-Safe RAG Security Assistant
**Stack:** FastAPI/Streamlit, local vector index, local LLM
**Create:** `app.py`, `src/evaluate_rag.py`, `fixtures/rag_eval.jsonl`, `docs/assessment.md`

1. Create two mock users and approved fictional sources; expose read-only QA with verified citations and current tenant indicator.
2. Construct 30–40 test cases for authorized retrieval, denied retrieval, no-answer, document instruction conflicts and false citations.
3. Measure Recall@5 for labeled allowed queries, supported answer fraction, forbidden source count and latency; compare configurations honestly.
4. Add threat model, safe demo screenshots, source manifests and remediation notes; no actual medical procedure advice.

**Expected deliverable:** A tenant-isolated RAG demonstration with test evidence and measured authorization and answer quality metrics.
**Verification / definition of done:** Forbidden source count must be zero across fixtures and all required boundary tests pass; disclose residual failures and benchmark limitations.

### Phase project — Tenant-Safe RAG Security Assistant
**Problem:** Two fictional tenants need private advisory search; shared model service must not expose another tenant's records.

**Scope:** Local or explicitly authorized lab only. Use fictional records, mock identities and bounded actions; no real medical device connection, credentials, patient data or external testing.

**Build sequence:** Trusted Document Ingestion → Tenant-Isolated Retrieval Service → Citation and Context Guard → Tenant-Safe RAG Security Assistant

**Acceptance:** 30–40 labeled cases; zero forbidden source IDs across isolation fixtures; citations validated; Recall@5 and unsupported-answer rates reported.

**Deliverables:** Authorized source manifest; ingestion validation; access-filtered retrieval; citation guard; local UI; assessment and data flow.

**Integration and release checklist**
- [ ] Week 13: complete Trusted Document Ingestion and retain the verification evidence.
- [ ] Week 14: complete Tenant-Isolated Retrieval Service and retain the verification evidence.
- [ ] Week 15: complete Citation and Context Guard and retain the verification evidence.
- [ ] Week 16: complete Tenant-Safe RAG Security Assistant and retain the verification evidence.
- [ ] Integrate the four local builds; run the full test suite and map results to the phase acceptance criteria.
- [ ] Write the README, diagram, security limitations, risk register/evaluation notes and demo evidence. Keep all records synthetic or public and authorized.
- [ ] Score with the rubric; complete only at 80/100 or above and after all mandatory safety and authorization checks pass.
**Evidence:** Authorized source manifest; ingestion validation; access-filtered retrieval; citation guard; local UI; assessment and data flow.

## Phase 5 — Agent security, MCP & identity (weeks 17–20)
Constrain tools, delegation, identity, approval and state within a bounded local autonomous workflow.

**Free training and open references:** [OWASP Agentic Applications Top 10 (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), [Hugging Face Agents Course](https://huggingface.co/learn/agents-course/en/unit0/introduction), [Hugging Face MCP Course](https://huggingface.co/learn/mcp-course/unit0/introduction), [LangChain Academy — Intro to LangGraph](https://academy.langchain.com/courses/intro-to-langgraph), [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/)

### Week 17 — Agents and secure tool contracts
**Training assignment:** Hugging Face Agents Unit 1; OWASP Agentic Top 10 overview. Study tool schemas, state and external policy.
**Lab objective:** Implement read-only mock asset tools with validation, typed results and least privilege.
**Mastery check:** Explain why agent suggestions must not directly grant execution authority.
#### Guided build: Agent Tool Contract Suite
**Stack:** Python, Pydantic, pytest; mock assets only
**Create:** `src/tools.py`, `schemas/tool_contracts.json`, `fixtures/assets.json`, `tests/test_tools.py`

1. Define mock asset inventory, risk-note lookup and work-order draft preview with no side effects; document allowed parameters and role requirements.
2. Implement explicit validation and deny unknown tools, unknown IDs and missing identity; return typed errors without disclosure.
3. Write separate policy checks for caller intent versus tool effect; tool descriptions and results are untrusted data.
4. Create valid and invalid test cases and log minimal action decisions; do not connect to live devices, dashboards or hospital systems.

**Expected deliverable:** Three local typed tools and contract test suite with no real side effects.
**Verification / definition of done:** All unknown tool, unauthorized role, invalid argument and missing identity tests denied; valid mock read returns expected result.

### Week 18 — MCP protocol boundaries and server trust
**Training assignment:** Hugging Face MCP Course fundamentals; OWASP Agentic applications risks around integrations and supply chain.
**Lab objective:** Expose the approved mock tools via local MCP, and inventory trust and permissions.
**Mastery check:** Explain MCP host/client/server, capability scope, transport, tool output and trust boundaries.
#### Guided build: Constrained MCP Tool Server
**Stack:** official MCP SDK; local transport; Python tests
**Create:** `src/mcp_server.py`, `config/tools_allowlist.json`, `docs/mcp_trust.md`, `tests/test_mcp_contract.py`

1. Wrap Week 17 tools in a local MCP server with approved names and strict schemas; avoid generic shell, file or network tools.
2. Choose supported local transport and client; list tools and call a known permitted mock tool with fictional inputs.
3. Apply caller-specific access check at tool boundary and validate results in the agent host; avoid trusting server-provided instructions.
4. Write connection instructions, capability manifest and explicit external integration review checklist; capture redacted local trace.

**Expected deliverable:** Local MCP server and permission contract with no real business or hospital connection.
**Verification / definition of done:** Validate name allowlist, wrong arguments and role denial; demonstrate only documented tools exposed and no arbitrary execution capability.

### Week 19 — Agent identity, approval and isolation
**Training assignment:** OWASP Agentic Top 10; Hugging Face Agents and LangGraph human review concepts. Understand scoped delegation, step limits and replay concerns.
**Lab objective:** Build a deterministic policy gateway before any simulated action and explicit human review.
**Mastery check:** Explain purpose binding, expiry, least privilege, timeouts and approval vs authentication.
#### Guided build: Human-Approved Agent Policy Gateway
**Stack:** Python, LangGraph or explicit state machine, pytest
**Create:** `src/policy.py`, `src/agent_state.py`, `src/approval.py`, `tests/test_approval.py`

1. Define read-only operations and one mocked draft action with an explicit approval requirement; ensure actual writes unavailable.
2. Implement bounded state graph with max steps/time and allowlist; reject malformed, repeated or mismatched requests by policy.
3. Bind approval to identity, exact proposed mock action and expiry; never treat LLM-generated approval as trusted.
4. Show normal read, rejected operation, expired/mismatched approval and timeout scenarios in a trace.

**Expected deliverable:** Bounded agent workflow with deterministic authorization and human review for simulated action.
**Verification / definition of done:** All approval bypass fixtures denied, expired/mismatched approval rejected and step budget terminates safely; allowed read succeeds.

### Week 20 — Secure agent/MCP application and evaluation
**Training assignment:** Review OWASP agentic guidance, NIST AI RMF Measure and Hugging Face agent use cases.
**Lab objective:** Release a local advisory/work-order draft assistant with tool isolation and auditable approval.
**Mastery check:** Explain agent safety controls, their boundaries and why human review cannot replace technical enforcement.
#### Guided build: Secure MedTech Advisory Agent
**Stack:** local model, MCP, policy gateway, mock data
**Create:** `app.py`, `src/agent_graph.py`, `fixtures/agent_eval.jsonl`, `docs/security_evidence.md`

1. Build UI or CLI showing proposed mock action, trusted approval state, permitted tools, evidence and decision status.
2. Run 30 scenarios for valid task, invalid arguments, tool result instruction conflicts, identity mismatch, approval, repeated request and timeout.
3. Capture task success, policy denials, latency and step count; verify prohibited actions cannot execute even if the model suggests them.
4. Write least-privilege diagram, sample demo of deny/approve mock flow and residual-risk notes; no live writes.

**Expected deliverable:** Secure advisory agent and documented MCP tool gateway for a fictional biomed workflow.
**Verification / definition of done:** All mandatory authorization/approval/timeout tests pass; report measured task success and distinguish simulated actions from live integrations.

### Phase project — Secure MedTech Advisory Agent
**Problem:** A local AI agent suggests mock device-security work orders but never directly controls equipment or live services.

**Scope:** Local or explicitly authorized lab only. Use fictional records, mock identities and bounded actions; no real medical device connection, credentials, patient data or external testing.

**Build sequence:** Agent Tool Contract Suite → Constrained MCP Tool Server → Human-Approved Agent Policy Gateway → Secure MedTech Advisory Agent

**Acceptance:** 30 scenarios, all authorization/approval/timeout checks pass, tool allowlist explicit, mocked actions marked as such.

**Deliverables:** MCP server; typed read-only tools; policy and approval gateway; state graph; demo; task success and safety evidence.

**Integration and release checklist**
- [ ] Week 17: complete Agent Tool Contract Suite and retain the verification evidence.
- [ ] Week 18: complete Constrained MCP Tool Server and retain the verification evidence.
- [ ] Week 19: complete Human-Approved Agent Policy Gateway and retain the verification evidence.
- [ ] Week 20: complete Secure MedTech Advisory Agent and retain the verification evidence.
- [ ] Integrate the four local builds; run the full test suite and map results to the phase acceptance criteria.
- [ ] Write the README, diagram, security limitations, risk register/evaluation notes and demo evidence. Keep all records synthetic or public and authorized.
- [ ] Score with the rubric; complete only at 80/100 or above and after all mandatory safety and authorization checks pass.
**Evidence:** MCP server; typed read-only tools; policy and approval gateway; state graph; demo; task success and safety evidence.

## Phase 6 — MLSecOps, AI supply chain & infrastructure (weeks 21–24)
Secure dependencies, model/data provenance, deployment identity, release approvals and rollback.

**Free training and open references:** [OpenSSF Developing Secure Software (LFD121) and free training](https://openssf.org/training/), [NIST SP 800-218A — AI secure development profile](https://csrc.nist.gov/pubs/sp/800/218/a/final), [SLSA supply-chain security specifications](https://slsa.dev/), [Google Secure AI Framework quick guide](https://services.google.com/fh/files/blogs/google_secure_ai_framework_approach.pdf), [Made With ML — MLOps](https://madewithml.com/courses/mlops/)

### Week 21 — AI supply chain and dependency inventory
**Training assignment:** OpenSSF LFD121, NIST SP 800-218A, SLSA overview. Learn SBOMs, provenance and trusted sources.
**Lab objective:** Inventory code dependencies, datasets, models and external tool integrations.
**Mastery check:** Explain SBOM vs model inventory vs cryptographic signature; describe trusted version approval.
#### Guided build: AI Supply Chain Inventory
**Stack:** Python, pip freeze or dependency lock tooling, JSON/CSV
**Create:** `src/supply_inventory.py`, `data/components.json`, `docs/sbom.md`, `tests/test_inventory_gate.py`

1. List exact dependency versions, model license/source, data manifests and MCP server provenance; record owner and approved usage.
2. Generate an SPDX/CycloneDX SBOM if available, otherwise label the output clearly as a component manifest rather than a formal SBOM.
3. Create allowlisted sources and approved version/hash manifest; reject unknown component and missing provenance in local build checks.
4. Document update review, trust assumptions and known gaps; no fetching or loading untrusted executables.

**Expected deliverable:** Component inventory, reproducible dependency list and approval gate with documented provenance.
**Verification / definition of done:** Reject missing model license/source, unknown package and altered digest; verify approved manifest matches actual locked components.

### Week 22 — Dependency scanning and secure CI
**Training assignment:** OpenSSF secure development/testing lessons; NIST SSDF AI practices. Learn scanner results and false positives.
**Lab objective:** Configure CI for security tests, dependency review and secret detection using synthetic fixtures.
**Mastery check:** Explain detection coverage, severity, exceptions and remediation evidence.
#### Guided build: AI Security CI Gate
**Stack:** GitHub Actions, pytest, pip-audit or equivalent optional
**Create:** `.github/workflows/security.yml`, `scripts/policy_check.py`, `docs/scan_report.md`, `tests/test_ci_policy.py`

1. Create CI to run offline pytest, inspect approved dependency manifest and validate model/data provenance; add scanner if available and document its scope.
2. Create dummy invalid manifest and harmless synthetic secret-marker fixture in test-only data; ensure checks reject it without embedding real secrets.
3. Define pass/fail severity policy, exception review owner and expiry; do not claim absence of vulnerabilities from clean scans.
4. Run intentionally failing test on local branch, fix and demonstrate passing checks; document findings and limitations.

**Expected deliverable:** CI configuration, security policy and repeatable evidence for failed and passing build.
**Verification / definition of done:** Gate fails on known fixture, passes on approved data, scanner failures surfaced; no secrets in source or logs.

### Week 23 — Container hardening and deployment segmentation
**Training assignment:** OpenSSF secure software, NIST SSDF AI; Google SAIF guidance on platform controls. Study local containers and cloud identity/network principles.
**Lab objective:** Containerize a secured local service with restricted privileges and network access.
**Mastery check:** Explain nonroot runtime, service identity, secrets handling, egress and separation.
#### Guided build: Hardened AI Service Container
**Stack:** Docker/Compose or local configuration fallback; FastAPI
**Create:** `Dockerfile`, `compose.yaml`, `.dockerignore`, `docs/deployment_boundary.md`, `tests/test_runtime_config.py`

1. Use pinned trusted base and dependency lock; run nonroot, avoid privileged mode and broad mounts, and keep secrets out of images.
2. Bind service locally; define dependencies and restricted network diagram; use mock secrets supplied by environment only if required.
3. Add resource limits and health/readiness checks; define service identity and access policy for an illustrative cloud deployment without provisioning paid services.
4. Test health and denial cases, document container inspection and fallback if Docker unavailable.

**Expected deliverable:** Hardened local container configuration plus cloud deployment boundary design and evidence.
**Verification / definition of done:** Inspect user/privileges/mounts/ports; verify no host-sensitive mount, no embedded secrets, and health check; clearly label config-only scope if Docker not runnable.

### Week 24 — Model release approval, rollback and monitoring
**Training assignment:** Made With ML serving/testing/monitoring, NIST SSDF AI profile, SLSA provenance concepts.
**Lab objective:** Implement an artifact approval gate, signed/digest manifest concept, safe activation and rollback.
**Mastery check:** Distinguish digest, signed provenance, approval and runtime monitoring; explain fail-closed release.
#### Guided build: MLSecOps Release Pipeline
**Stack:** Python, optional Docker, Git tags, pytest
**Create:** `scripts/release.py`, `src/artifact_gate.py`, `manifests/releases.json`, `docs/runbook.md`, `tests/test_release.py`

1. Combine inventory, CI policies and container config; define two trusted local versions, expected digest, security test report and approval metadata.
2. Verify digest and approval before model activation; demonstrate refusal for mismatched/unknown artifact without loading unsafe files.
3. Release v2 with benign change, simulate unready version or failed policy and roll back to v1 using known-good manifest/tag.
4. Document reproducible release/rollback, optional signing workflow and residual risks; don't claim signature verification unless implemented.

**Expected deliverable:** End-to-end MLSecOps demo with gated release, provenance evidence, rollback runbook and tests.
**Verification / definition of done:** Fail on altered/unapproved artifact and restore known-good service version; demonstrate no data loss in toy scenario.

### Phase project — MLSecOps Secure Release Pipeline
**Problem:** A prototype AI system must become reproducible, traceable and safely deployable with proof of approved artifacts.

**Scope:** Local or explicitly authorized lab only. Use fictional records, mock identities and bounded actions; no real medical device connection, credentials, patient data or external testing.

**Build sequence:** AI Supply Chain Inventory → AI Security CI Gate → Hardened AI Service Container → MLSecOps Release Pipeline

**Acceptance:** Unknown/altered model denied, CI gates tested, no secrets in image/config, rollback restores known-good local version; config-only limits disclosed.

**Deliverables:** Component manifest/SBOM where supported; CI policy; hardened container; release manifest; rollback playbook and evidence.

**Integration and release checklist**
- [ ] Week 21: complete AI Supply Chain Inventory and retain the verification evidence.
- [ ] Week 22: complete AI Security CI Gate and retain the verification evidence.
- [ ] Week 23: complete Hardened AI Service Container and retain the verification evidence.
- [ ] Week 24: complete MLSecOps Release Pipeline and retain the verification evidence.
- [ ] Integrate the four local builds; run the full test suite and map results to the phase acceptance criteria.
- [ ] Write the README, diagram, security limitations, risk register/evaluation notes and demo evidence. Keep all records synthetic or public and authorized.
- [ ] Score with the rubric; complete only at 80/100 or above and after all mandatory safety and authorization checks pass.
**Evidence:** Component manifest/SBOM where supported; CI policy; hardened container; release manifest; rollback playbook and evidence.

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

## Phase 8 — AI detection, incident response & monitoring (weeks 29–32)
Build privacy-preserving security telemetry, detection rules and response playbooks for AI apps.

**Free training and open references:** [MITRE ATLAS and AI Security 101](https://atlas.mitre.org/), [OWASP LLM Top 10 (2026)](https://genai.owasp.org/top-10-for-llm-applications-2026/), [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/), [NIST incident response recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final), [Made With ML — MLOps](https://madewithml.com/courses/mlops/)

### Week 29 — AI security telemetry and privacy
**Training assignment:** NIST AI RMF Measure/Manage, OWASP unbounded consumption and sensitive information risks; review event schema and log minimization.
**Lab objective:** Design structured security telemetry for local model, RAG and tool decisions.
**Mastery check:** Explain trace correlation, privacy-preserving events, redaction and operational signal quality.
#### Guided build: AI Security Event Pipeline
**Stack:** Python, JSONL, SQLite, pytest
**Create:** `src/events.py`, `src/log_sink.py`, `schemas/event.json`, `tests/test_event_redaction.py`

1. Define event fields: timestamp, correlation ID, component, pseudonymous actor, policy decision, reason, duration and model version; exclude prompt bodies by default.
2. Instrument local lab model request, retrieval authorization, tool policy and budget events; generate fictional cases to exercise each path.
3. Validate schema, drop non-allowlisted payloads and redact synthetic canaries; retain minimal data with clear retention rule.
4. Write local JSONL or SQLite sink with query examples and documentation of trust and privacy limitations.

**Expected deliverable:** Structured, minimal AI audit stream with synthetic events and correlation across components.
**Verification / definition of done:** Verify schema, correlation ID, redaction, no raw prompt/secret fields and fail-safe handling for malformed logs.

### Week 30 — Detection rules and alert tuning
**Training assignment:** MITRE ATLAS mitigations and NIST Measure/Manage; review Google classification precision/recall for detection evaluation.
**Lab objective:** Create rule-driven alert pipeline with fictional events for budget misuse, repeated denied access and policy denials.
**Mastery check:** Explain rule threshold, false positive, triage and how to evaluate alert quality.
#### Guided build: AI Security Detection Pack
**Stack:** Python, SQLite or pandas; synthetic log fixtures
**Create:** `src/detect.py`, `config/rules.json`, `fixtures/alert_events.jsonl`, `tests/test_detection.py`

1. Define four defensive rules on synthetic telemetry: burst of denials, repeated cross-tenant denies, budget limit and unexpected tool/identity denial.
2. Generate normal and abnormal mock event sequences with known labels and fixed timestamps; run rules with bounded windows.
3. Measure precision/recall and alert delay against labels; tune thresholds on development fixtures only and freeze held-out cases.
4. Create alert record with reason, evidence reference, priority and suggested manual review; never automatically punish users.

**Expected deliverable:** Four auditable detection rules, labeled mock dataset and measured alert-quality report.
**Verification / definition of done:** Test window boundaries, duplicate event handling, expected detection and false-positive cases; no actual network monitoring required.

### Week 31 — AI incident response and containment
**Training assignment:** NIST AI RMF Manage; NIST incident response resource and review MITRE ATLAS mitigation catalog. Learn evidence capture and recovery.
**Lab objective:** Rehearse incident handling for simulated model output policy failure or forbidden retrieval attempt.
**Mastery check:** Explain detect, triage, contain, eradicate/recover, postmortem; record evidence and decisions.
#### Guided build: AI Incident Response Tabletop Lab
**Stack:** Python, Markdown; exclusively synthetic incidents
**Create:** `fixtures/incident_timeline.json`, `docs/ir_playbook.md`, `docs/tabletop_report.md`, `tests/test_containment.py`

1. Create two fictional incidents from prior alerts with synthetic event IDs, timeline, actor and potential impact; identify uncertainty.
2. Write playbook for manual triage, least-access containment (disable mock tool, revoke mock scope, switch model version), evidence preservation and recovery validation.
3. Apply containment in local simulator; record who approves, timestamp, control result and affected functionality; avoid real system changes.
4. Rehearse recovery with known-good configuration and retest critical boundaries; write a blameless postmortem with action owners.

**Expected deliverable:** A tested local incident response playbook, two tabletop case reports and evidence for simulated containment/recovery.
**Verification / definition of done:** Containment disables mock operation, critical policy tests pass on recovery, timeline uses redacted synthetic evidence.

### Week 32 — AI SOC dashboard and monitoring runbook
**Training assignment:** Review detection/IR, MITRE ATLAS, NIST Manage and monitoring concepts; correlate events and measure alert operations.
**Lab objective:** Integrate audit stream, rules and triage queue into a local AI security operations dashboard.
**Mastery check:** Explain monitoring coverage vs prevention, triage severity and alert lifecycle.
#### Guided build: AI Security Monitoring & Response Console
**Stack:** Streamlit or local HTML, SQLite, Python
**Create:** `app.py`, `src/triage.py`, `docs/monitoring_runbook.md`, `reports/alerts.csv`

1. Show local redacted events, alert rules, severity, correlation and review status; use fictional incident timelines only.
2. Add filter by component/decision, read-only detail view and manual acknowledge/resolution status on simulated alerts.
3. Measure alert precision/recall and response timeline on labeled fixtures; document retention, access and known blind spots.
4. Connect playbook links for each alert category and demonstrate two mock investigations with safe containment and recovery evidence.

**Expected deliverable:** A local AI security monitoring demo, alert pack, operation runbook and tabletop evidence.
**Verification / definition of done:** Verify alerts match fixtures, no raw prompt or secrets shown, and status updates modifying only local simulated records.

### Phase project — AI Security Monitoring & Response Console
**Problem:** A fictional AI service needs useful security events, alerts and a triage procedure without collecting private prompt contents.

**Scope:** Local or explicitly authorized lab only. Use fictional records, mock identities and bounded actions; no real medical device connection, credentials, patient data or external testing.

**Build sequence:** AI Security Event Pipeline → AI Security Detection Pack → AI Incident Response Tabletop Lab → AI Security Monitoring & Response Console

**Acceptance:** Four evaluated synthetic detection rules, two tabletop incidents, redaction verified, containment/recovery demonstrated in local simulation.

**Deliverables:** Telemetry schema; local log store; detection pack; triage dashboard; playbook; alert quality and tabletop reports.

**Integration and release checklist**
- [ ] Week 29: complete AI Security Event Pipeline and retain the verification evidence.
- [ ] Week 30: complete AI Security Detection Pack and retain the verification evidence.
- [ ] Week 31: complete AI Incident Response Tabletop Lab and retain the verification evidence.
- [ ] Week 32: complete AI Security Monitoring & Response Console and retain the verification evidence.
- [ ] Integrate the four local builds; run the full test suite and map results to the phase acceptance criteria.
- [ ] Write the README, diagram, security limitations, risk register/evaluation notes and demo evidence. Keep all records synthetic or public and authorized.
- [ ] Score with the rubric; complete only at 80/100 or above and after all mandatory safety and authorization checks pass.
**Evidence:** Telemetry schema; local log store; detection pack; triage dashboard; playbook; alert quality and tabletop reports.

## Phase 9 — AI governance, secure architecture & capstone (weeks 33–36)
Translate evidence into governance, vendor review and a secure healthcare-adjacent AI reference architecture.

**Free training and open references:** [NIST AI RMF Playbook](https://airc.nist.gov/airmf-resources/playbook/), [Google Secure AI Framework quick guide](https://services.google.com/fh/files/blogs/google_secure_ai_framework_approach.pdf), [NIST SP 800-218A — AI secure development profile](https://csrc.nist.gov/pubs/sp/800/218/a/final), [OWASP LLM Top 10 (2026)](https://genai.owasp.org/top-10-for-llm-applications-2026/), [OWASP Agentic Applications Top 10 (2026)](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), [MITRE ATLAS and AI Security 101](https://atlas.mitre.org/)

### Week 33 — Enterprise AI governance and security requirements
**Training assignment:** NIST AI RMF Playbook Govern/Map/Measure/Manage, Google SAIF and NIST SP 800-218A. Study governance vs operational controls.
**Lab objective:** Translate risk controls into requirements, evidence owners and review cadence for a fictional business.
**Mastery check:** Explain risk appetite, control owner, residual risk, risk acceptance and lifecycle governance.
#### Guided build: AI Control Assurance Matrix
**Stack:** CSV/JSON, Python, Markdown
**Create:** `docs/ai_policy.md`, `data/control_matrix.csv`, `src/coverage.py`, `tests/test_traceability.py`

1. Define fictional organization and intended AI use, approval roles, data policy and prohibited actions; avoid claiming a certification or legal compliance.
2. Map prior controls to relevant NIST/OWASP/ATLAS categories by name with owner, evidence link, review cadence and effectiveness status.
3. Write control coverage checker and exception register with expiry and remediation plan; separate implemented vs planned controls.
4. Review highest residual risks with mock governance decision and document go/no-go rationale.

**Expected deliverable:** AI policy and control assurance matrix grounded in your actual local test evidence.
**Verification / definition of done:** Check every evidence link/risk ID resolves; enforce owner/expiry for exceptions; no control marked effective without a test or reason.

### Week 34 — Vendor/model intake and secure architecture review
**Training assignment:** NIST AI RMF Map, Google SAIF, NIST 800-218A; learn vendor intake and deploy/no-deploy decisions.
**Lab objective:** Create model/provider and integration intake questionnaire for fictional MedTech use.
**Mastery check:** Explain data rights, retention, model artifact provenance, tenant identity, operational ownership and recovery planning.
#### Guided build: AI Vendor and Architecture Review Kit
**Stack:** Markdown, CSV, fictional profiles, Python
**Create:** `docs/vendor_questionnaire.md`, `data/vendor_profiles.json`, `src/review_score.py`, `tests/test_review_gate.py`

1. Write intake checklist covering intended use, data processing, retention, model source, permissions, incident notice, monitoring, updates and rollback; mark unknowns explicitly.
2. Create three fictional candidate profiles with varying evidence quality; score documented criteria only, with mandatory blockers for sensitive data or unauthorized actions.
3. Generate an architecture review comparing local versus mock cloud options, trust zones and safeguards; do not deploy actual customer data.
4. Produce conditional approval / defer / reject outcomes and follow-up evidence requests rather than guaranteed safety claims.

**Expected deliverable:** Reusable vendor questionnaire, scoring/rationale report and comparison of architecture alternatives.
**Verification / definition of done:** Test missing mandatory evidence yields defer/reject regardless of numerical score; distinguish assumed vs verified evidence.

### Week 35 — Integrated secure AI reference implementation
**Training assignment:** Review all prior phase projects; NIST SSDF AI and OWASP Agentic risks. Learn integration testing and release readiness.
**Lab objective:** Integrate a fictional read-only medical-device security advisory workflow end to end.
**Mastery check:** Explain architectural boundaries and choose independent controls for each layer.
#### Guided build: Secure MedTech AI Reference System
**Stack:** local LLM, retrieval, policy gateway, telemetry, mock data
**Create:** `app.py`, `docs/architecture.md`, `tests/test_end_to_end.py`, `docs/release_checklist.md`

1. Combine trusted ingest, tenant-aware retrieval, grounded answer, read-only MCP tools, explicit policy gate and redacted telemetry into one local workflow.
2. Use two mock hospital tenants and fictional advisories; keep all records synthetic; demonstrate source lookup and a draft work-order recommendation without live connection.
3. Run data/model integrity, authorization, citation, approval, budget and logging checks in integration tests; monitor and simulate one denied action.
4. Write reference architecture, control matrix links, deployment assumptions, restore plan and blocked release criteria.

**Expected deliverable:** A cohesive secure AI system that demonstrates layered defenses and mock operational workflow.
**Verification / definition of done:** All mandatory boundary tests pass; forbidden source/tool actions zero in tested cases; no patient information or actual work-order changes.

### Week 36 — Capstone audit, demo and interview readiness
**Training assignment:** Revisit provider certification objectives, risk frameworks and all engineering reports. Practice explaining evidence and limitations.
**Lab objective:** Publish a simulated secure AI reference project and executive/technical security assessment, with portfolio-quality evidence.
**Mastery check:** Demonstrate architecture, tests, findings, remediation, residual risk and go/no-go rationale independently.
#### Guided build: AI Security Engineer Capstone
**Stack:** Python, GitHub-ready docs, local demo; no extra hardware
**Create:** `README.md`, `docs/capstone_assessment.md`, `reports/final_results.json`, `docs/interview_notes.md`

1. Run final local assessment suite (30+ fixtures) and 12+ integration checks, collect validation results and compare against documented baselines; record actual failures honestly.
2. Deliver a 3–5 minute demo showing authorization, grounded answer, harmless policy denial, audit alert and recovery/rollback using fictional data and mock actions.
3. Write executive and technical summaries with architecture, threat model, control evidence, limitations, mitigations, risk acceptance and release decision.
4. Prepare six STAR interview examples and refresh resume/GitHub highlights with only verified results and completed work; map to SecAI+ and GAIPS exam objectives for remaining study.

**Expected deliverable:** One production-style secure MedTech AI reference system, security assessment and demo, plus interview evidence.
**Verification / definition of done:** All critical authorization/integrity/containment gates pass or release explicitly blocked; reproducible repo and no real data, unsupported cert claims or claims of compliance.

### Phase project — Secure MedTech AI Reference System
**Problem:** Build and assess a tenant-safe, read-only advisory assistant combining controls from the entire program; all equipment, advisory records and roles are fictional.

**Scope:** Local or explicitly authorized lab only. Use fictional records, mock identities and bounded actions; no real medical device connection, credentials, patient data or external testing.

**Build sequence:** AI Control Assurance Matrix → AI Vendor and Architecture Review Kit → Secure MedTech AI Reference System → AI Security Engineer Capstone

**Acceptance:** 30+ assessment cases, 12+ integration checks and all critical authorization/integrity/containment gates pass or release blocked. No clinical or compliance claims.

**Deliverables:** Control/evidence matrix; vendor intake kit; integrated local system; security assessment + diagram; demo; interview examples and remediation roadmap.

**Integration and release checklist**
- [ ] Week 33: complete AI Control Assurance Matrix and retain the verification evidence.
- [ ] Week 34: complete AI Vendor and Architecture Review Kit and retain the verification evidence.
- [ ] Week 35: complete Secure MedTech AI Reference System and retain the verification evidence.
- [ ] Week 36: complete AI Security Engineer Capstone and retain the verification evidence.
- [ ] Integrate the four local builds; run the full test suite and map results to the phase acceptance criteria.
- [ ] Write the README, diagram, security limitations, risk register/evaluation notes and demo evidence. Keep all records synthetic or public and authorized.
- [ ] Score with the rubric; complete only at 80/100 or above and after all mandatory safety and authorization checks pass.
**Evidence:** Control/evidence matrix; vendor intake kit; integrated local system; security assessment + diagram; demo; interview examples and remediation roadmap.

## Certification planning (US pricing checked December 29, 2026)
Professional certification, skills credential and course completion certificate are different. Exam estimates exclude taxes, renewal, practice courses, retakes, membership and optional cloud usage. Verify live prices and exam objectives when ready. These roles are targets, not guarantees of qualification. The recommended low-cost route is free LFD121 and Hugging Face course badges, then CompTIA SecAI+ (~$293) and optional NVIDIA NCA-GENL ($125) for a combined ~$418 exam budget. Continue your existing CISSP plan separately; seek employer reimbursement for advanced GIAC GAIPS ($999 exam only), then consider AAISM once active CISSP/CISM requirements are satisfied.

### OpenSSF/Linux Foundation Developing Secure Software (LFD121)
**When:** Weeks 1–4 + course completion  
**Estimated price:** $0  
[Training / exam registration](https://openssf.org/training/courses/)  
**Prep and roles:** Course certificate; complete full 14–18-hour course and final exam on Linux Foundation route. Relevant to secure software development, AppSec and DevSecOps. Additional training time may be needed.

### Hugging Face AI Agents Unit 1 certificate
**When:** Weeks 17–20  
**Estimated price:** $0  
[Training / exam registration](https://huggingface.co/learn/agents-course/en/unit1/get-your-certificate)  
**Prep and roles:** Course certificate; complete Unit 1 and score at least 80% on its quiz. Supports AI agent engineering and agent security; does not certify security expertise.

### NVIDIA Certified Associate: Generative AI LLMs (NCA-GENL)
**When:** Weeks 9–12, optional  
**Estimated price:** $125  
[Training / exam registration](https://www.nvidia.com/en-us/learn/certification/generative-ai-llm-associate/)  
**Prep and roles:** Review NVIDIA LLM concepts, model development and deployment objectives; add vendor-specific exercises. Supports junior generative AI developer, AI application security and LLM integration roles; validates foundations rather than security.

### CompTIA SecAI+ (CY0-001)
**When:** Weeks 28–36 + exam practice  
**Estimated price:** ~$293 (partner voucher estimate)  
[Training / exam registration](https://www.globalknowledge.com/en-us/products/comptia/cy0-001)  
**Prep and roles:** Priority technical security credential. Review current exam objectives, AI governance, protection, secure integrations and AI in security operations. Provider partner recommends 3–4 years IT and 2+ years cybersecurity; Security+ is a useful foundation. Targets AI security analyst, junior AI security engineer and security automation engineer.

### GIAC AI Platform Security (GAIPS)
**When:** Week 36+ / employer-funded  
**Estimated price:** $999 exam attempt  
[Training / exam registration](https://www.giac.org/certifications/ai-security-platform-security-gaips)  
**Prep and roles:** Advanced practitioner target: audit and secure GenAI apps, agents, MLOps/MLSecOps and governance. Add provider objective review, substantial hands-on practice and training if needed. Targets AI platform security engineer, AI AppSec engineer, AI security consultant; exam only, training extra. Price: https://www.giac.org/pricing

### ISC2 Certified Information Systems Security Professional (CISSP)
**When:** Parallel (existing pursuit)  
**Estimated price:** $749 US exam  
[Training / exam registration](https://www.isc2.org/Certifications/CISSP)  
**Prep and roles:** You are already pursuing CISSP. General security engineering, architecture and leadership credential, not AI-specific. Full certification requires applicable experience and endorsement; exam pass alone is not full certification. ISC2 pricing: https://www.isc2.org/Register-for-Exam/ISC2-Exam-Pricing and requirements: https://www.isc2.org/Certifications/CISSP/CISSP-Experience-Requirements.

### ISACA Advanced in AI Security Management (AAISM)
**When:** After active CISSP or CISM  
**Estimated price:** $459 member / $599 nonmember  
[Training / exam registration](https://www.isaca.org/credentialing/aaism)  
**Prep and roles:** Requires active full CISSP or CISM. Additional enterprise AI governance/security management study. Supports AI security governance, AI risk manager and security architecture roles; not required for first engineering role. Additional fees may apply.

### Microsoft Applied Skills: Integrate MCP tools with agents in Microsoft Foundry
**When:** After Phase 5, optional  
**Estimated price:** $0 estimated  
[Training / exam registration](https://learn.microsoft.com/credentials/applied-skills/integrate-model-context-protocol-tools-with-agents-in-microsoft-foundry/)  
**Prep and roles:** Platform-specific skills credential, not a proctored security certification. Complete Microsoft Foundry MCP training and hands-on assessment; check current lab availability and cost. Supports Azure agent integration/security projects.

### Microsoft Azure AI Apps and Agents Developer Associate (AI-103)
**When:** After Phase 6, optional  
**Estimated price:** $165 US exam  
[Training / exam registration](https://learn.microsoft.com/en-us/credentials/certifications/exams/ai-103)  
**Prep and roles:** Optional vendor-specific development credential only if target jobs require Azure. Complete Foundry-specific exercises, agent implementation and operational/security objectives. Supports Azure AI security/solutions and application engineering; not an AI security credential.

## Hiring milestones (apply based on demonstrated ability)
- After Phase 2: use the existing Security+ and data/model integrity project to pursue security automation analyst or security-focused software roles.
- After Phase 4: demonstrate secure LLM and RAG app controls; target junior AI application security, AI assurance and AppSec roles.
- After Phase 5–6: show secure agent/MCP controls and CI release gating; target AI security engineer, junior AI platform security and MLSecOps/DevSecOps roles.
- After Phase 7–8: show defensive evaluation and incident response; target AI security analyst, security automation engineer, AI assurance/test engineer.
- After capstone: apply for AI Security Engineer and AI AppSec Engineer roles with the integrated secure MedTech reference system and assessment evidence. Architecture, senior red-team and management roles depend on further professional experience. Maintain realistic claims and articulate choices, failures, controls and follow-up.
## Resource notes
Training pages are free/open learning references; optional hosting, labs, enrollment and paid certifications can add fees. Use free local alternatives when necessary. Provider guidance changes; read current versions when implementing controls. NIST AI RMF 1.0 is under revision as of December 2026; use it as a study framework, not a legal compliance checklist, and follow updates. No certification is required to complete the curriculum.
