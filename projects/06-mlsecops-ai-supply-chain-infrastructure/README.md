# MLSecOps Secure Release Pipeline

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

## Evidence to record
- Repository/demo:
- Test results and metrics:
- Risk/limitations:
- Rubric score /100:
