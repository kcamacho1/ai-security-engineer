# Secure MedTech AI Reference System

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

## Evidence to record
- Repository/demo:
- Test results and metrics:
- Risk/limitations:
- Rubric score /100:
