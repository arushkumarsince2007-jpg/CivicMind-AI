# 🚀 CivicMind AI
### An AI Workforce for Automated Civic Complaint Resolution

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-8E44AD?style=for-the-badge)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?style=for-the-badge&logo=openai&logoColor=white)

**AgentathonX 2026 Submission — Team CivicMind**

> Upload a photo of a civic issue → AI detects what it is → finds the right authority → drafts a formal complaint → you approve → it's emailed → tracked. Six agents, each with one job, no single "do everything" chatbot.

---

## 📸 What it does

```
Upload photo of a pothole
        ↓
🔍 Validation Agent   — is this a real, usable photo? (blur/size/flatness checks)
        ↓
👁️ Vision Agent        — what civic issue is this?
        ↓
🏛️ Authority Agent      — which department handles this, in this city?
        ↓
✍️ NLP Agent             — draft a formal complaint letter (GPT-4o-mini)
        ↓
🧑‍⚖️ You review & approve
        ↓
📤 Automation Agent       — emails the complaint
        ↓
📊 Tracking Agent           — logs the status change
```

---

## 🧠 What ML is actually being used (read this before the pitch)

An earlier version of this README overclaimed what the vision model does. Here's the honest breakdown of every AI/ML component actually running in this codebase:

| Component | What it really is | What it can detect |
|---|---|---|
| **YOLOv8 (`yolov8n.pt`)** | A **stock, COCO-pretrained** object detector from Ultralytics — **not** fine-tuned on Indian roads or civic data (that claim has been removed; fine-tuning is listed under Future Enhancements below, not shipped) | Objects that happen to be in COCO's 80 classes: traffic lights, fire hydrants, benches, stop signs, parking meters |
| **Heuristic pothole/garbage detectors** (`vision_agent.py`) | **Classical computer vision** (OpenCV — contour shape analysis for potholes, edge-density + color-variance for garbage), **not** a neural network | Pothole-like dark road patches, garbage-pile-like textures — real, running code, meaningfully less accurate than a trained model would be |
| **Validation Agent** | Real image-quality heuristics (Laplacian blur variance, size check, flatness/near-solid-color check via OpenCV) | Rejects unreadable, tiny, blurry, or blank-frame uploads — **not** an NSFW/meme classifier (that's still a roadmap item) |
| **NLP Agent** | A real API call to **OpenAI's `gpt-4o-mini`** | Drafts the formal complaint letter text from the detected issue + location |
| **Authority Agent** | A hardcoded lookup dict (Lucknow, Delhi, else generic) | **Not** yet RAG/vector-search backed — that's a real roadmap item, not shipped |

**Why this matters:** COCO (what YOLOv8n is pretrained on) has no "pothole" or "garbage" class — no amount of confidence-threshold tuning makes stock YOLOv8n detect them. The heuristic layer above exists specifically to cover that gap honestly, labeled `(heuristic)` everywhere in the app's own output, so a result never looks more authoritative than it is.

---

## 🤖 The six agents

1. **Vision Agent** — YOLOv8 (COCO classes) + OpenCV heuristics (pothole/garbage) — see table above
2. **Validation Agent** — real image-quality gate (blur/size/flatness), rejects unusable uploads before wasting a YOLO/OpenAI call
3. **NLP Agent** — GPT-4o-mini drafts the formal complaint letter
4. **Authority Agent** — routes to the correct department (hardcoded city lookup today; RAG-based routing is a roadmap item)
5. **Automation Agent** — sends the approved complaint via email (SMTP)
6. **Tracking Agent** — logs every status transition (draft → sent) for an audit trail

---

## 🧑‍⚖️ Human-in-the-loop by design

Nothing is emailed automatically. The AI-generated draft is shown to the user first — they can edit it, then click **Approve & Send**. This is a deliberate choice, not a missing feature: it prevents spam, false complaints, and unintended automation from an imperfect vision model.

---

## 🗂️ Project structure

```
CivicMind-AI/
├── backend/
│   ├── main.py                     FastAPI app — /report/ and /approve/ endpoints
│   ├── agents/
│   │   ├── vision_agent.py           YOLOv8 + heuristic pothole/garbage detection
│   │   ├── validation_agent.py        Real image-quality checks
│   │   ├── nlp_agent.py                 GPT-4o-mini complaint drafting
│   │   ├── authority_agent.py            Department lookup by city
│   │   ├── automation_agent.py            Sends the complaint email
│   │   └── tracking_agent.py               Status-change audit logging
│   ├── database/db.py                SQLAlchemy engine + session (SQLite)
│   ├── models/complaint_model.py       Complaint table schema
│   ├── requirements.txt
│   └── .env.example                    ⬅ copy to .env and fill in your own keys
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
└── .gitignore
```

---

## 🚀 Setup

### 1. Clone & install
```bash
git clone https://github.com/arushkumar-aiml/CivicMind-AI.git
cd CivicMind-AI/backend
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

### 2. Configure secrets
```bash
cp .env.example .env
```
Fill in:
- `OPENAI_API_KEY` — from [platform.openai.com](https://platform.openai.com/api-keys)
- `SENDER_EMAIL` / `SENDER_PASSWORD` — a Gmail address + an [App Password](https://myaccount.google.com/apppasswords) (not your normal Gmail password)

### 3. Run the backend
```bash
uvicorn main:app --reload
```
First run downloads `yolov8n.pt` automatically (~6MB, one-time, needs internet).

### 4. Open the frontend
Open `frontend/index.html` in a browser. Update the API URL in `script.js` if your backend isn't on `localhost:8000`.

---

## ☁️ Deployment

This is a **FastAPI backend + static frontend**, not a single-file Streamlit app — so it doesn't deploy to Streamlit Community Cloud (that's built for single Python scripts, not multi-file REST APIs with a separate JS frontend). It deploys cleanly to:

- **Render** or **Railway** — both have free tiers, auto-detect FastAPI via `requirements.txt` + a start command (`uvicorn main:app --host 0.0.0.0 --port $PORT`)
- **Fly.io** — good if you want more control, needs a `Dockerfile`

Serve `frontend/` as a static site on the same platform (or Vercel/Netlify) and point `script.js`'s API base URL at your deployed backend's URL.

---

## 🔐 Security note

`.env` must never be committed — it's excluded via `.gitignore`, and `.env.example` is the safe template. If a real key is ever pushed accidentally, revoke it immediately at the issuing platform, generate a new one, and scrub it from git history (not just delete the file):
```bash
bfg --delete-files .env
git reflog expire --expire=now --all
git gc --prune=now --aggressive
git push --force
```

---

## 🔭 Future enhancements (honestly, not shipped yet)

- Fine-tune YOLOv8 on a real pothole/garbage dataset (e.g. Roboflow's public pothole datasets) to replace the OpenCV heuristic layer
- RAG-based authority routing (vector search over a real municipal directory, not a hardcoded dict)
- Real NSFW/meme image classifier for the Validation Agent
- `status_history` DB table for queryable tracking (currently logs to stdout)
- Basic test suite (`tests/test_validation.py`, `tests/test_vision_agent.py`)

---

## 🛠 Tech stack

| Layer | Tech |
|---|---|
| Backend | FastAPI, SQLAlchemy, SQLite |
| Vision | YOLOv8 (Ultralytics, COCO-pretrained) + OpenCV heuristics |
| NLP | OpenAI `gpt-4o-mini` |
| Email | smtplib (Gmail SMTP) |
| Frontend | HTML, CSS, vanilla JavaScript |

---

## 👥 Team CivicMind

- **Arush Kumar** — Backend & agent orchestration
- **Adeel** — Vision agent
- **Aniket** — NLP agent
- **Akash** — Authority mapping
- **Hamza** — Automation & email pipeline
- **Abhay** — Database & infrastructure
- **Ayushi** — Frontend & UX

---

## 📜 License

MIT License

---

<sub>Team CivicMind · AgentathonX 2026</sub>
