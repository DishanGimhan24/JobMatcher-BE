"# JobMatcher-BE" 
# AI Job Matcher (`job-matcher-ai`)

An AI-powered job suitability evaluator built with a **Python FastAPI** backend (using Google Gemini + Pydantic structured outputs) and a **Next.js (TypeScript)** frontend[cite: 1]. Paste any job description (in any language) to get a suitability verdict (`SUITABLE`, `PARTIAL_MATCH`, or `NOT_SUITABLE`), match score, skill/location gap analysis, and tailored CV tips[cite: 1].

---

## Project Structure

```text
job-matcher-ai/
├── BE/                     # Python FastAPI Backend
│   ├── api.py              # FastAPI endpoints (/evaluate, /profile, /health)
│   ├── matcher.py          # Gemini AI job evaluation & Pydantic schema
│   ├── my_profile.txt      # Your skills, experience & location constraints
│   ├── requirements.txt    # Python dependencies
│   └── .env                # Secret API keys (ignored by Git)
└── job-matcher-fe/         # Next.js Frontend (TypeScript + Tailwind + Yarn)
    ├── app/                # App Router pages & API proxy routes
    ├── lib/                # Profile types & defaults
    └── .env.local          # Local frontend config (ignored by Git)
```

---

## Prerequisites

* **Python 3.12+** (with `pip` and `venv`)[cite: 1, 2]
* **Node.js 18+** and **Yarn**[cite: 1]
* A **Google AI Studio API Key** (`GEMINI_API_KEY`)[cite: 1]

---

## 1. Clone the Repository

```bash
git clone <your-repo-url>
cd job-matcher-ai
```

---

## 2. Backend Setup (`BE/`)

### A. Create & Activate Virtual Environment

**Windows (PowerShell / CMD):**
```powershell
cd BE
python -m venv venv
venv\Scripts\activate
```
*(If `python` is not recognized on Windows, use `py -m venv venv`[cite: 2]).*

**macOS / Linux:**
```bash
cd BE
python3 -m venv venv
source venv/bin/activate
```

### B. Install Dependencies

Ensure `BE/requirements.txt` contains:
```text
fastapi
uvicorn
google-genai
pydantic
python-dotenv
```

Install all packages:
```bash
pip install -r requirements.txt
```

### C. Configure Environment & Candidate Profile

1. Create a `.env` file inside `BE/`:
   ```env
   GEMINI_API_KEY=your_google_ai_studio_api_key_here
   ```
2. Create or update `BE/my_profile.txt` with your target roles, skills, experience, and location/visa constraints[cite: 1].

### D. Run the Backend Server

```bash
uvicorn api:app --reload --port 8000
```

* **API Base URL:** `http://127.0.0.1:8000`[cite: 1]
* **Interactive Swagger Docs:** `http://127.0.0.1:8000/docs`[cite: 1]

*(Optional: You can also test the CLI evaluator directly without running the server via `python matcher.py`[cite: 1]).*

---

## 3. Frontend Setup (`job-matcher-fe/`)

Open a **second terminal** window and navigate to the frontend directory[cite: 1]:

```bash
cd job-matcher-fe
yarn install
```

### A. Configure Frontend Environment

Create a `.env.local` file inside `job-matcher-fe/`:
```env
PYTHON_BACKEND_URL=[http://127.0.0.1:8000](http://127.0.0.1:8000)
```

### B. Run the Next.js Development Server

```bash
yarn dev
```

* **Job Analyzer UI:** `http://localhost:3000`[cite: 1]
* **Manage Skills UI:** `http://localhost:3000/skills`[cite: 1]

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Check if the FastAPI server is running[cite: 1] |
| `POST` | `/evaluate` | Analyze a job description (`{"jobDescription": "..."}`)[cite: 1] |
| `GET` | `/profile` | Read the current `my_profile.txt` contents[cite: 1] |
| `POST` | `/profile` | Update `my_profile.txt` (`{"content": "..."}`)[cite: 1] |

---

## Git Hygiene (`.gitignore`)

Never commit virtual environments, `node_modules`, or secret `.env` files to GitHub[cite: 1, 2]. Ensure your root `.gitignore` includes:

```gitignore
# Python
venv/
.venv/
__pycache__/
*.pyc

# Node / Next.js
node_modules/
.next/

# Environment Secrets
.env
.env.local
```