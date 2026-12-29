# Tenant-Safe RAG Security Assistant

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

## Evidence to record
- Repository/demo:
- Test results and metrics:
- Risk/limitations:
- Rubric score /100:
