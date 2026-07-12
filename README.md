# 🚀 MCP Agent Hub

A modular **Multi-Agent AI Platform** built with **LangChain** and the **Model Context Protocol (MCP)**.

This project demonstrates how multiple AI agents can collaborate through a **Planner → Executor → Agent** workflow while exposing business capabilities through independent MCP servers.

> **Current Status:** 🚧 In Active Development

---

## ✨ Features

- 🤖 Multi-Agent Architecture
- 🔗 Model Context Protocol (MCP)
- 🧠 LangChain Agents
- 📋 Planner-Executor Workflow
- ⚡ Parallel Task Execution (`asyncio`)
- 🏗️ Extensible `BaseAgent`
- 📦 Agent Registry
- ✅ Structured Output using Pydantic
- 🔌 Easily Add New Agents

---

# 🏛️ System Architecture

```text
                          User
                            │
                            ▼
                     Supervisor Agent
                            │
                            ▼
                         Planner
                            │
                  Structured Task List
                            │
                            ▼
                        Executor
                            │
                  (Parallel Execution)
                            │
                            ▼
                     Agent Registry
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
    HR Agent         Travel Agent      Finance Agent*
        │                  │
        ▼                  ▼
   HR MCP Server     Weather MCP Server
        │                  │
        ▼                  ▼
 Employee Service     Weather Service

*Coming Soon
```

---

# 📂 Project Structure

```text
mcp-agent-hub/

├── agents/
│   ├── base_agent.py
│   ├── hr_agent.py
│   ├── travel_agent.py
│   └── supervisor_agent.py
│
├── planner/
│   ├── planner.py
│   └── schema.py
│
├── executor/
│   ├── executor.py
│   └── schema.py
│
├── registry/
│   ├── agent_registry.py
│   ├── agent_metadata.py
│   └── decorators.py
│
├── servers/
│   ├── hr_server.py
│   └── weather_server.py
│
├── services/
│   ├── employees_service.py
│   └── weather_service.py
│
├── data/
│   └── employee.json
│
├── .env
├── requirements.txt
└── README.md
```

---

# 🧩 Workflow

### Step 1 – User Query

```text
What's Ravi Kumar's salary and what's the weather in Delhi?
```

↓

### Step 2 – Planner

Breaks the request into independent tasks.

```json
{
  "tasks": [
    {
      "agent": "hr",
      "task": "What is Ravi Kumar's salary?"
    },
    {
      "agent": "travel",
      "task": "What is the weather in Delhi?"
    }
  ]
}
```

↓

### Step 3 – Executor

Executes all tasks concurrently.

```python
results = await asyncio.gather(*tasks)
```

↓

### Step 4 – Agent Registry

Maps the task to the correct specialist agent.

```python
agent = agent_registry.get(task.agent)
```

↓

### Step 5 – Specialized Agents

Each agent communicates with its own MCP Server.

```text
HR Agent
    │
    ▼
HR MCP Server
    │
    ▼
Employee Service
```

```text
Travel Agent
    │
    ▼
Weather MCP Server
    │
    ▼
Open-Meteo API
```

---

# 🛠 MCP Servers

## HR MCP Server

Available Tools

- `get_employee()`
- `get_salary()`
- `get_manager()`
- `get_leave_balance()`

---

## Weather MCP Server

Available Tools

- `get_weather()`

---

# 🤖 Available Agents

## HR Agent

Handles:

- Employee Information
- Salary
- Manager
- Leave Balance

---

## Travel Agent

Handles:

- Weather
- Temperature
- Forecast

---

# ⚙️ Technologies Used

- Python 3.14
- LangChain
- Model Context Protocol (MCP)
- LangChain MCP Adapter
- OpenAI GPT Models
- Pydantic
- AsyncIO

---

# 🚀 Getting Started

## Clone the repository

```bash
git clone https://github.com/<your-username>/mcp-agent-hub.git

cd mcp-agent-hub
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file

```env
OPENAI_API_KEY=your_openai_api_key
```

---

## Run the Project

```bash
python -m agents.supervisor_agent
```

---

# 💬 Example

### Input

```text
What's Ravi Kumar's salary and what's the weather in Delhi?
```

### Planner Output

```text
✓ HR Task

✓ Travel Task
```

### Executor

```text
Running tasks in parallel...
```

### Response

```text
Ravi Kumar's salary is ₹25,00,000.

The current weather in Delhi is 30°C with 84% humidity.
```

---

# 📈 Current Progress

- ✅ BaseAgent
- ✅ HR MCP Server
- ✅ Weather MCP Server
- ✅ HR Agent
- ✅ Travel Agent
- ✅ Planner
- ✅ Executor
- ✅ Parallel Task Execution
- ✅ Agent Registry

### 🚧 Coming Soon

- Finance Agent
- Plugin Architecture
- Dynamic Agent Discovery
- Response Synthesizer
- Conversation Memory
- Logging & Observability
- Docker Support
- Streamlit UI

---

# 🎯 Learning Outcomes

This project demonstrates:

- Building AI Agents with LangChain
- Model Context Protocol (MCP)
- Multi-Agent Systems
- Planner–Executor Architecture
- Parallel Task Execution
- Structured LLM Output
- Registry Design Pattern
- Extensible Software Architecture
- AI System Orchestration

---

# 🤝 Contributing

Contributions, ideas, and improvements are welcome.

Feel free to fork the repository and submit a pull request.

---

# 📜 License

This project is released under the MIT License.

---

## ⭐ If you found this project useful, consider giving it a star!