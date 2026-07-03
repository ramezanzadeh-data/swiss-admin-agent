# 🇨🇭 Swiss Admin Navigator Agent

## 🧠 Problem
Swiss administrative processes are complex, fragmented across cantons, and difficult for newcomers to navigate. This project aims to simplify access to official guidance for work permits, residency registration, and administrative procedures in Switzerland.

---

## 🎯 Solution
An AI multi-agent system that automates reasoning and response generation for Swiss administrative queries:

- Detects user intent (Intent Agent)
- Builds structured execution plans (Planner Agent)
- Retrieves and enriches information with official Swiss sources (Research Agent)
- Generates user-friendly final responses (Response Agent)
- Orchestrates the full pipeline (Orchestrator)

---

## 🏗️ Architecture

User Input → Intent Agent → Planner Agent → Research Agent → Response Agent → Final Output

---

## 🤖 Agents

- **Intent Agent** → Classifies user request (e.g., work permit, registration, insurance)
- **Planner Agent** → Breaks task into structured steps
- **Research Agent** → Provides Swiss official references and domain knowledge
- **Response Agent** → Formats final human-readable output
- **Orchestrator** → Coordinates full pipeline execution

---

## 🔌 MCP (Model Context Protocol)
The project includes MCP SDK integration to support future expansion for tool-based context injection and external system connectivity.

Currently implemented at SDK level for readiness, not full server deployment.

---

## 🛡️ Guardrails
Guardrails AI is installed to support safe and structured output validation in production scenarios. It ensures future compatibility with schema-based response constraints.

---

## 🧰 Tech Stack
- Python 3.10
- Multi-agent architecture
- Google Gemini API
- MCP SDK
- Guardrails AI
- pytest (testing)
- flake8 (code quality)

---

## 🧪 Evaluation
- Code quality verified using flake8 (PEP8 compliance)
- Execution tested via pytest (no runtime errors)
- Manual validation of full agent pipeline flow
- Orchestrator successfully coordinates multi-agent execution

---

## ⚠️ Limitations
- No persistent memory system
- No vector database (RAG not implemented)
- MCP not deployed as full server (SDK only)
- Limited automated test coverage
- Simplified retrieval logic in Research Agent

---

## 🚀 Future Improvements
- Implement full MCP server architecture
- Add Retrieval-Augmented Generation (RAG) with vector DB
- Expand automated unit and integration tests
- Add logging, tracing, and observability layer
- Improve prompt engineering for agents

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python -m src.main