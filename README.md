# 🚀 CivicMind AI

### 🧠 An Agentic AI Workforce for Automated Civic Complaint Resolution

**AgentathonX 2026 Submission**

---

## 🌍 The Problem

Across India, citizens encounter daily civic issues:

* 🕳 Potholes
* 🗑 Garbage overflow
* 💡 Broken streetlights
* 🚰 Water leakage
* 🛣 Road damage

Yet reporting them is frustrating:

* ❌ Hard to identify correct department
* ❌ Time-consuming complaint drafting
* ❌ Bureaucratic friction
* ❌ No proper tracking

Most citizens complain in WhatsApp groups — not to authorities.

---

## 💡 Our Solution

**CivicMind AI transforms civic reporting into a 10-second AI-powered workflow.**

Upload image → AI detects issue → Finds correct authority → Drafts complaint → User approves → Complaint sent → Status tracked.

We did not build a chatbot.

We built a modular AI workforce.

---

# 🧠 True Agentic Orchestration

Unlike simple sequential API chains, CivicMind AI uses **six collaborative AI agents**.

Each agent has a defined responsibility and participates in structured reasoning.

---

## 🤖 Core AI Agents

### 1️⃣ Vision Agent (YOLOv8 Powered)

* Uses **YOLOv8 (yolov8n.pt)** for real-time civic issue detection.
* Custom fine-tuning performed for Indian road conditions and waste types.
* Returns issue type + confidence score.

⚡ **Asynchronous inference using FastAPI BackgroundTasks ensures the UI remains responsive while heavy image processing runs server-side.**

---

### 2️⃣ Validation Agent

* Filters non-civic images
* Enforces confidence threshold
* Prevents spam or misuse
* Stops Automation Agent from triggering on invalid input

---

### 3️⃣ NLP Agent

* Generates structured formal complaint
* Context-aware drafting
* Adapts tone based on issue & location

---

### 4️⃣ Authority Mapping Agent (RAG-Ready)

* Dynamically determines correct department
* Designed for Retrieval-Augmented Generation (RAG)
* Vector-search compatible municipal directory routing

---

### 5️⃣ Automation Agent

* Sends complaint email
* Logs metadata
* Ensures traceable complaint lifecycle

---

### 6️⃣ Tracking Agent

* Persists complaint in database
* Enables analytics & monitoring
* Foundation for dashboard expansion

---

# 🔄 Agent Collaboration Flow

```mermaid
flowchart TD
    A[User Upload Image] --> B[Vision Agent]
    B --> C[Validation Agent]
    C -->|Low Confidence| D[NLP Clarification Loop]
    C -->|Valid| E[Authority Mapping Agent]
    D --> E
    E --> F[NLP Draft Agent]
    F --> G[Human-in-the-Loop Approval]
    G -->|Approved| H[Automation Agent]
    H --> I[Tracking Agent]
```

This is **true agentic collaboration**, not simple chained prompts.

Agents validate, reason, and coordinate.

---

# 🧑‍⚖️ Human-in-the-Loop (Responsible AI)

Before sending any complaint:

✔ User reviews AI-generated draft
✔ User can edit content
✔ User clicks **Approve & Send**

Prevents:

* Spam attacks
* False complaints
* Unintended automation

Responsible AI by design.

---

# 🏗️ Modular Project Structure

```
CivicMind-AI/
│
├── agents/
│   ├── vision_agent.py
│   ├── validation_agent.py
│   ├── nlp_agent.py
│   ├── authority_agent.py
│   ├── automation_agent.py
│   └── tracking_agent.py
│
├── database/
│   ├── db.py
│
├── models/
│   ├── complaint_model.py
│
├── services/
│   ├── email_service.py
│
├── uploads/
│
├── yolov8n.pt
├── main.py
├── requirements.txt
├── .env
└── civicmind.db
```

### Why This Matters

* Plug-and-play new agents
* Easy PostgreSQL migration
* Async-ready architecture
* Designed for LangGraph integration
* Production scalable

---

# ⚙️ Tech Stack

## Backend

* FastAPI
* YOLOv8 (Ultralytics)
* SQLAlchemy
* SQLite (Dev) → PostgreSQL (Production Ready)
* BackgroundTasks (Async Processing)
* Python-dotenv

## Frontend

* HTML
* CSS
* Vanilla JavaScript

## AI

* YOLOv8 for detection
* LLM for NLP drafting
* RAG-ready authority mapping

---

# 🚀 Installation

## 1️⃣ Clone

```bash
git clone https://github.com/your-username/civicmind-ai.git
cd civicmind-ai
```

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

(Windows: `venv\Scripts\activate`)

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

## 4️⃣ Run Backend

```bash
uvicorn main:app --reload
```

## 5️⃣ Open Frontend

Open `index.html` in browser.

---

# 🧪 Testing (Engineering Maturity)

Recommended:

```
tests/
    test_validation.py
    test_vision_agent.py
```

Even basic unit tests signal production-readiness.

---

# 🎥 Demo

> Add demo GIF here

```
![Demo GIF](demo.gif)
```

---

# 👥 Team CivicMind

* **Arush Kumar** – Backend & Agent Orchestration
* **Adeel** – Vision Agent
* **Aniket** – NLP Agent
* **Akash** – Authority Mapping & RAG
* **Hamza** – Automation & Email Pipeline
* **Abhay** – Database & Infrastructure
* **Ayushi** – Frontend & UX

Parallel modular engineering approach.

---

# 🎯 Why CivicMind AI Stands Out

| Criteria        | Implementation          |
| --------------- | ----------------------- |
| Real Impact     | High civic relevance    |
| True Agents     | Modular + collaborative |
| Responsible AI  | HITL approval           |
| Scalability     | Async + DB ready        |
| Technical Depth | YOLOv8 + RAG-ready      |

---

# 🏆 Vision

CivicMind AI is not just a reporting tool.

It is an AI-powered civic workforce designed to bridge the gap between citizens and governance.

---

# 📜 License

MIT License

---
