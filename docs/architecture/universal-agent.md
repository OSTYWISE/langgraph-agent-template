# Universal Agent Architecture

This template ships with a default LangGraph-based universal agent designed as a clean, general-purpose LLM chatbot starter.

## Goals
- Provide a strong default architecture without locking you into one provider.
- Keep routing, tool execution, and generation nodes separated.
- Make extension points explicit for MCP tool connectors and custom subagents.
- Use Schema-Guided Reasoning (SGR) schemas to make orchestration and generation auditable.
- Keep prompts and provider wiring modular for fast iteration across LLM vendors.

## Runtime graph
- Entry node: `orchestrator`
- Conditional routes:
  - `ask_user` for ambiguous input
  - `tool` for the default `think` tool
  - `subagent_analyst` for complex, multi-step requests
  - `subagent_composer` for standard conversational requests
- Exit node: `finalize`

Graph file: `backend/app/agents/universal/core/graph.py`

## Components

### 1) Orchestrator (ReAct + routing)
- File: `backend/app/agents/universal/core/orchestrator.py`
- SGR planner file: `backend/app/agents/universal/core/sgr.py`
- Prompt file: `backend/app/agents/universal/core/prompts.py`
- Responsibilities:
  - interpret user message
  - generate a schema-validated SGR plan via LLM (with deterministic fallback)
  - select next action (`ask_user`, `use_tool`, `subagent_analyst`, `subagent_composer`, `finalize`)
  - provide routing reason and optional tool payload

### 2) LLM runtime
- File: `backend/app/agents/universal/core/llm.py`
- Responsibilities:
  - resolve provider config (`mock` or `openai`)
  - run text/structured generation
  - parse and validate strict JSON outputs against Pydantic schemas

### 3) MCP-style tools
- Files:
  - `backend/app/agents/universal/core/tools/base.py`
  - `backend/app/agents/universal/core/tools/thinking.py`
  - `backend/app/agents/universal/core/tools/registry.py`
- Tool contract:
  - `McpToolSpec` (name, description, input schema)
  - `McpToolRegistry` executes tools by name
- Default tool:
  - `think` (Claude-inspired thinking-tool pattern)
  - captures a short intermediate thought to improve planning quality

### 4) Generating subagents
- File: `backend/app/agents/universal/core/subagents.py`
- Default subagents:
  - `AnalystSubagent`
  - `ComposerSubagent`
- Optional SGR generation schemas:
  - `SgrAnalystOutput`
  - `SgrComposerOutput`
- Replace these with domain-specific nodes as your project evolves.

## External SGR references
- Official docs: [Schema-Guided Reasoning](https://abdullin.com/schema-guided-reasoning/)
- High-star implementation reference: [vamplabAI/sgr-agent-core](https://github.com/vamplabAI/sgr-agent-core)

## API surface
- Route: `POST /api/v1/agent/run`
- Files:
  - `backend/app/api/v1/agent.py`
  - `backend/app/schemas/agent.py`

## Extension guide
1. Add MCP/external tools by extending `core/tools/registry.py`.
2. Add or refine prompts in `core/prompts.py`.
3. Add new subagent node classes in `core/subagents.py` or split by domain.
4. Update orchestration routing heuristics in `core/orchestrator.py` and schemas in `core/sgr.py`.
5. Register new graph nodes/routes in `core/graph.py` and `core/enums.py`.
6. Add tests for every new route and tool behavior.

## Safety defaults
- Ambiguous messages are routed to clarification, not auto-executed.
- The graph enforces a max-step budget (`UNIVERSAL_AGENT_MAX_STEPS`).
- Every run returns a trace to support debugging and prompt iteration.
