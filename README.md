# CareerPath AI

**Live Demo:** _Coming soon — add the Vercel URL here after deployment._

CareerPath AI is a career guidance web application that helps students discover suitable careers and follow a structured 30-day learning plan with lectures, practice tasks, tests, progress tracking, and an AI mentor.

## Features

- **Authentication:** Sign up, log in, log out, and change password. Passwords are stored as hashes, never as plain text.
- **Student profile:** Save personal details, education information, interests, and current skills.
- **Career assessment:** Answer assessment questions to receive career matches with percentages.
- **Skill-gap analysis:** See which skills you already have and which skills you still need for your recommended career.
- **AI career recommendations:** Google Gemini generates personalised recommendations when an API key is configured. If no key is available or the AI service cannot be reached, the application automatically uses its local rule-based recommendation engine.
- **30-day learning roadmap:** Each career has a day-wise plan divided into modules.
- **Lectures and practice:** Every module includes free learning resources and a practical task.
- **Module tests:** Complete a short test after each module. Test answers are checked by the Python backend.
- **Progress tracking:** Mark modules complete, pass tests, and track overall progress, completed plan days, and the next module.
- **AI Mentor chat:** Ask questions about today's study plan, your roadmap, skills, projects, and internship preparation. Answers use your career, missing skills, roadmap, and progress when available.
- **Resources:** Browse free courses and project ideas for the recommended career.

## Tech Stack

| Layer | Technology |
| --- | --- |
| Frontend | React, React Router, Vite |
| Backend | Python, Flask, Flask-CORS |
| Database | SQLite |
| AI | Google Gemini API with a local rule-based fallback |

## Project Structure

The project is divided into small, single-purpose files so that each part is easy to understand and explain.

```text
careerpath-ai/
├── Backend/
│   ├── app.py                  # Creates and runs the Flask application
│   ├── auth.py                 # Password hashing and login tokens
│   ├── database.py             # SQLite database setup
│   ├── career_data.py          # Career, skill, roadmap, and resource data
│   ├── careers.py              # Career matching and skill-gap logic
│   ├── learning_data.py        # 30-day modules, lectures, tasks, and tests
│   ├── ai_engine.py            # Gemini career recommendations
│   ├── mentor.py               # AI Mentor logic and Gemini chat
│   ├── helpers.py              # Shared helper functions
│   ├── routes_auth.py          # Sign-up, login, logout, password routes
│   ├── routes_profile.py       # Student profile routes
│   ├── routes_assessment.py    # Assessment and AI recommendation routes
│   ├── routes_career.py        # Career and resource routes
│   ├── routes_learning.py      # Roadmap, module, and test routes
│   ├── routes_progress.py      # Progress routes
│   ├── routes_mentor.py        # AI Mentor chat route
│   ├── routes_basic.py         # Basic/health routes
│   └── requirements.txt        # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── pages/              # One React file for each page
│   │   ├── components/         # Reusable interface components
│   │   ├── hooks/              # Reusable React hooks
│   │   ├── api.js              # Communication with the Flask backend
│   │   ├── App.jsx             # Application routes
│   │   └── main.jsx            # React entry point
│   ├── index.html
│   ├── package.json
│   ├── vercel.json               # SPA routing for Vercel
│   └── vite.config.js
├── render.yaml                   # Render backend deployment settings
├── PROJECT_EXPLANATION.md      # Detailed project explanation and viva notes
└── README.md
```

## Run Locally on Windows

### Prerequisites

- Python 3
- Node.js and npm
- A modern web browser

Open the project folder in Visual Studio Code or another editor. The backend and frontend run in two separate terminals.

### 1. Start the backend

Open a terminal in the project root and run:

```powershell
cd Backend
pip install -r requirements.txt
python app.py
```

The backend starts at:

```text
http://127.0.0.1:5000
```

Keep this terminal open. The SQLite database is created automatically on the first run.

### 2. Start the frontend

Open a second terminal in the project root and run:

```powershell
cd frontend
npm install
npm run dev
```

Open the local address shown in the terminal, usually:

```text
http://localhost:5173/
```

#### Windows npm workaround

If npm fails with an error such as `spawn C:\WINDOWS\system32\cmd.exe ENOENT`, use:

```powershell
cd frontend
npm install --ignore-scripts
node .\node_modules\vite\bin\vite.js
```

Then open `http://localhost:5173/` in your browser.

## Optional: Enable Google Gemini AI

CareerPath AI works without an API key by using local recommendation and mentor logic. To enable real Gemini responses:

1. Create a free API key in [Google AI Studio](https://aistudio.google.com/apikey).
2. In the **backend terminal**, set the key before starting Flask.

   Windows PowerShell:

   ```powershell
   cd Backend
   $env:GEMINI_API_KEY="your-api-key-here"
   python app.py
   ```

3. Refresh the website and use the AI recommendation or AI Mentor feature.

The default model is `gemini-3.5-flash-lite`. You can select another available model before starting the backend:

```powershell
$env:GEMINI_MODEL="model-name"
python app.py
```

> **Security warning:** Never commit your API key to GitHub. Do not paste it into source code, screenshots, issues, or chat messages. Keep it only in your local environment variable or a local `.env` file that is ignored by Git. If a key is exposed, delete it in Google AI Studio and create a new one.

If Gemini is unavailable, the application falls back to local logic and tells the user which source produced the answer.

## Deployment (Vercel + Render, free tiers)

The frontend is deployed on **Vercel** and the Flask backend on **Render**.

### 1. Backend on Render

1. On [Render](https://render.com), choose **New → Web Service** and connect the GitHub repository `Rutuja1129/careerpath-ai`.
2. Render reads `render.yaml` from the repository root: root directory `Backend`, build command `pip install -r requirements.txt`, start command `gunicorn app:app`.
3. In the Render dashboard, set the environment variables:
   - `GEMINI_API_KEY` — your Gemini key. Enter it **only** in the Render dashboard, never in code or GitHub.
   - `GEMINI_MODEL` — `gemini-3.5-flash-lite`
   - `FRONTEND_URL` — your Vercel URL (fill this in after step 2, then redeploy).
4. Deploy and note the backend URL, for example `https://careerpath-ai-backend.onrender.com`.

### 2. Frontend on Vercel

1. On [Vercel](https://vercel.com), choose **Add New → Project** and import the same GitHub repository.
2. Set **Root Directory** to `frontend`.
3. Add the environment variable `VITE_API_URL` with the Render backend URL from step 1 (no trailing slash needed).
4. Deploy. `frontend/vercel.json` rewrites all routes to `index.html` so React Router pages such as `/roadmap` work on refresh.

### 3. Connect them

Set `FRONTEND_URL` on Render to the Vercel URL and redeploy the backend, so CORS allows the live frontend to call the API. Then replace the Live Demo placeholder at the top of this README with the Vercel URL.

> **Honest note about the database:** SQLite on Render's free tier is ephemeral. The database file is recreated on redeploys and restarts, so accounts, assessment results, and progress saved on the live site can reset. Local data on your own laptop is not affected. A persistent database (for example Render PostgreSQL) would be needed for permanent live data.

> **Free-tier note:** The Render free service sleeps when idle, so the first request after a break can take around a minute to wake up.

## Screenshots

Screenshots can be added here after capturing the Home, Career Test, Roadmap, Progress, and AI Mentor pages.

<!--
Example:
![CareerPath AI Home](docs/screenshots/home.png)
![30-Day Roadmap](docs/screenshots/roadmap.png)
![AI Mentor](docs/screenshots/ai-mentor.png)
-->

## Notes

- User passwords are hashed before storage.
- Assessment results, profile data, module completion, test results, and progress are saved in SQLite.
- The frontend displays data and sends requests; career matching, test checking, progress calculation, database work, and AI calls are handled by the Python backend.
- `PROJECT_EXPLANATION.md` contains a detailed explanation of the project flow and common viva questions.
