
---
![Architecture](assets/architecture.png)

## 🤖 Agents

### 1. Intent Agent
- Classifies user request into categories
- Example: work_permit, health_insurance

### 2. Planner Agent
- Breaks down the task into actionable steps
- Ensures structured reasoning

### 3. Research Agent
- Connects to MCP layer
- Retrieves official Swiss government sources

### 4. Response Agent
- Formats final response
- Adds authority + official links

---

## 🧩 MCP Layer (Model Context Protocol Style)

The MCP server provides structured access to official Swiss government data:

- SEM (State Secretariat for Migration)
- BAG (Federal Office of Public Health)
- ch.ch portal

This ensures **trusted and verifiable outputs**.

---

## 🔐 Safety Layer

- Blocks unsafe or irrelevant queries
- Ensures only valid administrative guidance is returned
- Prevents misuse of system

---

## ⚙️ Features

- Multi-agent reasoning system
- Official Swiss government knowledge integration
- MCP-style architecture
- Structured planning pipeline
- Safe response filtering

---

## 🧪 Example

### Input:
