# Secure MedTech Advisory Agent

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

## Evidence to record
- Repository/demo:
- Test results and metrics:
- Risk/limitations:
- Rubric score /100:
