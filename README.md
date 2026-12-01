<div align="center">

# 🛡️ IronSage AI

**Science-Based Fitness Intelligence Platform · Metabolic Calculators · Training & Nutrition Planners · RAG-Augmented AI Coach**

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.3-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-SQLAlchemy-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlalchemy.org/)
[![Bootstrap 5](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)](https://getbootstrap.com/)
[![Groq](https://img.shields.io/badge/Groq-Llama_3.1_8B-F55036?style=for-the-badge)](https://groq.com/)

[Overview](#overview) · [Showcase](#interface-showcase) · [Architecture](#ai--rag-architecture) · [Database](#database-schema) · [Quick Start](#quick-start) · [Structure](#project-structure)

<br />

<img src="docs/screenshots/hero.jpg" alt="IronSage AI Hero Landing Page" width="100%" />

</div>

---

## Overview

**IronSage AI** is a modular, server-rendered Flask web application built around a dark glassmorphism design system. It combines physiological calculators, structured training and dietary planners, persistent user analytics, and a resilient **AI Fitness Coach** powered by **Groq (`llama-3.1-8b-instant`)** with local **Retrieval-Augmented Generation (RAG)** and an automatic offline rule-engine fallback.

### Key Capabilities

- **Resilient AI Fitness Coach** — Conversational coaching via AJAX (`/ai/send`) backed by Groq Llama 3.1, contextualized with a local fitness knowledge corpus (`rag_service.py`), and guaranteed availability via a rule-based fallback (`get_local_expert_response`) when no API key or network is available.
- **Metabolic & Macro Calculators** — Precision **BMI**, **Protein**, and **Calorie / TDEE** engines (Mifflin-St Jeor equation) supporting both Metric and Imperial units with server-side input validation.
- **Workout & Nutrition Planners** — Structured split generation (`Strength`, `Hypertrophy`, `Endurance`) with sets, reps, tempo, and rest intervals, alongside dietary meal frameworks (`Standard`, `Vegetarian`, `Vegan`, `Keto`) mapped to caloric goals.
- **Personal Progress Dashboard** — Authenticated users automatically persist BMI, Calorie, and Protein calculations to SQLite and review historical metrics in a unified dashboard.
- **Security by Design** — Werkzeug password hashing, Flask-Login session protection (`@login_required`), strict user-scoped database queries, `.env` secret isolation, and XSS-safe Markdown rendering on the client.

---

## Interface Showcase

### Core Platform & AI Coaching

<table>
  <tr>
    <td width="50%" align="center">
      <strong>AI Fitness Coach (Groq + Local RAG)</strong><br /><br />
      <img src="docs/screenshots/ai-coach.jpg" alt="AI Fitness Coach Chat Interface" width="100%" />
    </td>
    <td width="50%" align="center">
      <strong>Member Analytics Dashboard</strong><br /><br />
      <img src="docs/screenshots/dashboard.jpg" alt="User Dashboard with Calculation Logs" width="100%" />
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <strong>Landing Hero & Navigation</strong><br /><br />
      <img src="docs/screenshots/hero.jpg" alt="IronSage AI Landing Page" width="100%" />
    </td>
    <td width="50%" align="center">
      <strong>Fitness Intelligence Suite</strong><br /><br />
      <img src="docs/screenshots/features-suite.jpg" alt="Fitness Intelligence Suite Feature Cards" width="100%" />
    </td>
  </tr>
</table>

### Metabolic Calculators

<table>
  <tr>
    <td width="33.3%" align="center">
      <strong>Calorie & Macro Target (TDEE)</strong><br /><br />
      <img src="docs/screenshots/calorie-calculator.jpg" alt="Calorie and Macro Target Calculator" width="100%" />
    </td>
    <td width="33.3%" align="center">
      <strong>Protein Requirements</strong><br /><br />
      <img src="docs/screenshots/protein-calculator.jpg" alt="Protein Requirements Calculator" width="100%" />
    </td>
    <td width="33.3%" align="center">
      <strong>Body Mass Index (BMI)</strong><br /><br />
      <img src="docs/screenshots/bmi-calculator.jpg" alt="BMI Calculator" width="100%" />
    </td>
  </tr>
</table>

### Training & Dietary Planners

<table>
  <tr>
    <td width="50%" align="center">
      <strong>Workout Routine Generator</strong><br /><br />
      <img src="docs/screenshots/workout-planner.jpg" alt="Workout Planner with Push Pull Split" width="100%" />
    </td>
    <td width="50%" align="center">
      <strong>Nutrition & Meal Framework</strong><br /><br />
      <img src="docs/screenshots/nutrition-planner.jpg" alt="Nutrition Planner and Daily Meals" width="100%" />
    </td>
  </tr>
</table>

---

## AI & RAG Architecture

Every message submitted in the AI Coach interface flows through a structured retrieval, augmentation, and fault-tolerant generation pipeline:

```mermaid
flowchart LR
    U["User Prompt (AJAX /ai/send)"] --> DB1["Persist User ChatMessage"]
    DB1 --> RAG["rag_service.py<br/>Token-Overlap Search over<br/>FITNESS_KNOWLEDGE_CORPUS"]
    DB1 --> HIST["Load Last 8<br/>ChatMessages"]
    RAG --> PROMPT["Augmented Prompt +<br/>System Persona + History"]
    HIST --> PROMPT
    PROMPT --> GROQ{"Groq API<br/>llama-3.1-8b-instant"}
    GROQ -- "Success" --> REPLY["Formatted Markdown Reply"]
    GROQ -- "No Key / Error" --> FALLBACK["get_local_expert_response()<br/>Rule Engine + RAG Context"]
    FALLBACK --> REPLY
    REPLY --> DB2["Persist AI ChatMessage<br/>& Render via formatMarkdown()"]
```

- **Local Knowledge Corpus (`services/rag_service.py`)**: Grounds responses with curated science-based articles covering hydration standards, hypertrophy volume/intensity, NREM recovery sleep, protein digestibility (DIAAS/leucine), and caloric energy balance.
- **Zero-Downtime Fallback (`services/ai_service.py`)**: If `GROQ_API_KEY` is unconfigured or the upstream API fails, the coach seamlessly drops back to keyword + RAG synthesis so the chat remains functional offline.

---

## Database Schema

Managed with **Flask-SQLAlchemy** on top of **SQLite** (`database/ironsage.db`):

| Model | Table | Purpose & Key Fields |
| :--- | :--- | :--- |
| `User` | `users` | Account identity (`username`, `email`, `password_hash`, `created_at`) |
| `CalculatorLog` | `calculator_logs` | Per-user saved calculations (`calc_type`: `bmi` \| `protein` \| `calorie`, JSON `inputs` & `outputs`) |
| `ChatSession` | `chat_sessions` | Named AI coaching conversation threads scoped to `user_id` |
| `ChatMessage` | `chat_messages` | Ordered message log (`sender`: `user` \| `ai`, `content`, `created_at`) |

All `CalculatorLog`, `ChatSession`, and `ChatMessage` rows cascade on deletion and are strictly filtered by `current_user.id`.

---

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Backend** | Python, Flask `3.0.3` (Application Factory + Blueprints) |
| **Database & ORM** | SQLite, Flask-SQLAlchemy `3.1.1` |
| **Auth & Security** | Flask-Login `0.6.3`, Werkzeug `3.0.3` password hashing, `python-dotenv` |
| **AI & Retrieval** | `groq` SDK (`llama-3.1-8b-instant`), custom token-overlap RAG engine |
| **Frontend & UI** | Jinja2, Bootstrap `5.3.3`, Bootstrap Icons, Outfit font, custom dark glassmorphism CSS & Vanilla JS |

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/ironsage-ai.git
cd ironsage-ai
```

### 2. Create & activate a virtual environment

```powershell
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and set your secrets (`.env` is gitignored and should never be committed):

```env
SECRET_KEY=replace_with_a_cryptographically_random_secret
FLASK_ENV=development
FLASK_DEBUG=True
DATABASE_URL=sqlite:///database/ironsage.db
GROQ_API_KEY=your_groq_api_key_here
```

> **Note:** Leaving `GROQ_API_KEY` blank or unset automatically activates the local rule-engine + RAG fallback for the AI Coach.

### 5. Run the application

```bash
python app.py
```

Open **`http://127.0.0.1:5000`** in your browser. SQLite tables are initialized automatically on first launch.

---

## Project Structure

```text
IronSage/
├── app.py                     # Application factory (create_app), blueprint & DB setup
├── config.py                  # Environment-mapped Config classes (dev / testing / prod)
├── requirements.txt           # Pinned Python dependencies
├── .env.example               # Environment variable template
│
├── models/
│   └── database.py            # SQLAlchemy models (User, CalculatorLog, ChatSession, ChatMessage)
│
├── routes/                    # Modular Flask Blueprints
│   ├── home.py                # Landing page (/)
│   ├── auth.py                # Registration, login, logout, and /auth/dashboard
│   ├── bmi.py                 # BMI calculator route & log persistence
│   ├── protein.py             # Protein calculator route & log persistence
│   ├── calories.py            # TDEE & macro calculator route & log persistence
│   ├── workout.py             # Workout split generator
│   ├── nutrition.py           # Dietary meal plan generator
│   └── ai.py                  # AI Coach view, /ai/send AJAX API, and session creation
│
├── services/                  # Pure domain logic & AI integration
│   ├── bmi_service.py         # Metric/Imperial BMI & healthy weight range engine
│   ├── protein_service.py     # Goal & activity-adjusted protein targets
│   ├── calorie_service.py     # Mifflin-St Jeor BMR/TDEE & macro split engine
│   ├── rag_service.py         # Local fitness corpus & token-overlap retriever
│   └── ai_service.py          # Groq Llama 3.1 client + local expert rule fallback
│
├── utils/
│   ├── helpers.py             # Unit conversions (lbs/kg, inches/cm) & formatting
│   └── validators.py          # Numeric bounds, email, username, and password validators
│
├── templates/                 # Jinja2 templates (Bootstrap 5 + dark glassmorphism)
├── static/
│   ├── css/style.css          # Custom dark glassmorphism design system
│   └── js/main.js             # Navbar scroll, AJAX chat handler, XSS-safe Markdown parser
└── docs/
    └── screenshots/           # UI showcase screenshots
```

---

## Roadmap

- Interactive session switching in the AI Coach sidebar to revisit any previous `ChatSession`
- Saving generated Workout and Nutrition plans to the user's dashboard history
- Vector-embedding RAG upgrade (FAISS / ChromaDB) over an expanded sports-science corpus
- Interactive progress charts on the member dashboard for BMI, weight, and caloric trends
