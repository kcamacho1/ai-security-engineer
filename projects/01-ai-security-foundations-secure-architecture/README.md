# AI Security Lab & Threat Model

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

## Evidence to record
- Repository/demo:
- Test results and metrics:
- Risk/limitations:
- Rubric score /100:
