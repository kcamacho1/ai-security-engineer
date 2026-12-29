# AI Security Monitoring & Response Console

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

## Evidence to record
- Repository/demo:
- Test results and metrics:
- Risk/limitations:
- Rubric score /100:
