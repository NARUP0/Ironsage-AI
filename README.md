# IronSage AI

IronSage AI is a premium, production-ready Flask-based fitness intelligence platform. It provides dynamic calculators, interactive planning tools, secure authentication, user dashboards, and an AI-powered Fitness Coach.

## Features

- **AI Fitness Coach**: Interactive coaching interface powered by Groq API with local fallback mechanisms.
- **Fitness Calculators**:
  - **BMI Calculator**: Body Mass Index classification, healthy weight target calculations.
  - **Protein Calculator**: Estimator for daily protein needs adjusted by weight, goals, and activity.
  - **Calorie Calculator**: Daily caloric targets and macronutrient splits (TDEE).
- **Workout Planner**: Plan workouts based on target goals, experience level, and equipment.
- **Nutrition Planner**: Guide nutrition strategies, macronutrients, and meal structures.
- **Authentication**: Fully functional user signup, login, and customized profile dashboard.
- **User Dashboard**: Save historical calculations (BMI, protein, calories) and monitor progress over time.

---

## Folder Structure

```text
IronSage/
│
├── app.py                # App entrypoint & Factory
├── config.py             # Config settings mapped to environment variables
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore specification
├── README.md             # Project documentation
│
├── data/                 # Raw data files
├── database/             # SQLite database directory (ignored in git)
│
├── static/               # Front-end static assets
│   ├── css/
│   │   └── style.css     # Premium custom dark styling (transitions, glassmorphism)
│   ├── js/
│   │   └── main.js       # Modern animations, scroll interaction, & AJAX handlers
│   └── images/
│
├── templates/            # Jinja2 HTML templates
│   ├── base.html         # Base template layout
│   ├── navbar.html       # Shared navigation menu
│   ├── footer.html       # Footer details
│   ├── index.html        # IronSage homepage
│   ├── bmi.html          # BMI calculator interface
│   ├── protein.html      # Protein requirements form
│   ├── calories.html     # Calorie/TDEE planner
│   ├── workout.html      # Personal workout planner
│   ├── nutrition.html    # Meal and diet planner
│   ├── ai_chat.html      # AI Fitness Coach chat screen
│   ├── login.html        # Authentication login screen
│   ├── register.html     # Authentication signup screen
│   ├── dashboard.html    # Saved calculations and analytics dashboard
│   └── 404.html          # Custom error page
│
├── routes/               # Modular Flask Blueprint endpoints
│   ├── home.py           # Landing and navigation
│   ├── bmi.py            # BMI handler
│   ├── protein.py        # Protein logic
│   ├── calories.py       # TDEE handler
│   ├── workout.py        # Workout configurations
│   ├── nutrition.py      # Nutrition recommendations
│   ├── ai.py             # Coach chat routing and AJAX endpoint
│   └── auth.py           # Login, sign-up, and session endpoints
│
├── services/             # Pure business logic and third-party API handlers
│   ├── bmi_service.py    # BMI algorithm and feedback rules
│   ├── protein_service.py# Protein distributions logic
│   ├── calorie_service.py# Mifflin-St Jeor TDEE formula
│   ├── rag_service.py    # Knowledge search algorithms for nutrition/fitness Q&A
│   └── ai_service.py     # AI query engine interface for Groq integration
│
├── models/               # SQLAlchemy Models
│   └── database.py       # User profiles, calculator logs, and chat records schema
│
└── utils/                # General helpers and inputs validator engine
    ├── helpers.py        # General utilities
    └── validators.py     # Validation functions
```

---

## Installation & Setup

### Prerequisites
- Python 3.8 or higher.

### Steps
1. **Clone/Navigate to the directory**:
   ```bash
   cd IronSage
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment**:
   - **Windows (PowerShell)**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure Environment Variables**:
   - Duplicate `.env.example` as `.env`:
     ```bash
     cp .env.example .env
     ```
   - Edit `.env` and fill in the values (e.g., `SECRET_KEY`, `GROQ_API_KEY`).

---

## Running Locally

To run the application locally:
```bash
python app.py
```
By default, the server runs on `http://127.0.0.1:5000` with debugger enabled.

---

## Future Roadmap

1. **Vector-Search RAG Integration**: Extend `rag_service.py` to use ChromaDB/FAISS to query external fitness guides.
2. **Wearable Integrations**: Synchronize with Fitbit, Apple Health, or Garmin APIs.
3. **Advanced Workout Routines**: Interactive timers, video guides, and progressive overload trackers.
4. **Social Sharing**: Share generated workout and nutrition plans with friends or trainers.
5. **Detailed Nutrition Logs**: Dynamic daily meal logger with macro progress bars.
