# ML Data and Model Integrity Gate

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

## Evidence to record
- Repository/demo:
- Test results and metrics:
- Risk/limitations:
- Rubric score /100:
