# CareerPath AI — Project Explanation (Viva Sathi)

## Project ek line madhe kay ahe?

CareerPath AI he student sathi career guidance website ahe — student career test deto, aani website tyachya interests aani skills varun konta career suit hoil, konta skill shikaycha, aani pudhcha roadmap kay ahe te sangte. AI recommendation pan ahe.

---

## Folder structure — konta file kay karto

```
careerpath-ai/
│
├── Backend/                  ← Python cha bhag (sagli logic ikde)
│   ├── app.py                ← Fakt server start karto (71 lines)
│   ├── database.py           ← Database tables banavto (SQLite)
│   ├── auth.py               ← Password hash + login token (security)
│   ├── career_data.py        ← Fakt career chi list: skills, roadmap, courses
│   ├── learning_data.py      ← 30 days plan: topics + test questions
│   ├── careers.py            ← Career logic: skill-gap, scoring, matching
│   ├── ai_engine.py          ← Google Gemini AI la call karto
│   ├── helpers.py            ← Lahan common functions
│   ├── routes_basic.py       ← API: server chalu ahe ka, career list
│   ├── routes_auth.py        ← API: signup, login, logout, password change
│   ├── routes_profile.py     ← API: profile baghne aani save karne
│   ├── routes_career.py      ← API: skills, analysis, roadmap, resources
│   ├── routes_assessment.py  ← API: career test + AI recommendation
│   ├── routes_progress.py    ← API: roadmap progress save karne
│   ├── routes_learning.py    ← API: learning plan, tick, test checking
│   ├── mentor.py             ← AI Mentor chat logic
│   ├── routes_mentor.py      ← API: mentor chat
│   └── requirements.txt      ← Python libraries chi list (Flask)
│
├── frontend/                 ← Website cha bhag (React, screen var disto)
│   └── src/
│       ├── main.jsx          ← Website suru karaycha entry (fakt 7 lines)
│       ├── App.jsx           ← Konta URL var konta page (routing)
│       ├── api.js            ← Backend sobat bolaycha code, ekach thikani
│       ├── data.js           ← Assessment che prashna
│       ├── styles.css        ← Website cha design / colours
│       ├── pages/            ← Pratyek screen cha vegla file
│       │   ├── Login.jsx         ← Login page
│       │   ├── Signup.jsx        ← Sign up page
│       │   ├── Home.jsx          ← Home / dashboard
│       │   ├── Assessment.jsx    ← Career test
│       │   ├── Results.jsx       ← Career matches
│       │   ├── SkillGap.jsx      ← Skill gap analysis
│       │   ├── Roadmap.jsx       ← 30-day learning plan (tick + test ikdech)
│       │   ├── Progress.jsx      ← Progress % aani counts
│       │   ├── Resources.jsx     ← Courses aani projects
│       │   ├── Mentor.jsx        ← AI Mentor chat page
│       │   ├── Profile.jsx       ← Profile
│       │   ├── Notifications.jsx ← Reminder messages
│       │   └── Settings.jsx      ← Theme, password, logout
│       ├── components/       ← Saglya pages var vaparnare pieces
│       │   ├── AppShell.jsx        ← Header + menu
│       │   ├── AiRecommendation.jsx← AI recommendation cha box
│       │   ├── ModuleCard.jsx      ← Ek module: lecture, tick, test
│       │   ├── ui.jsx              ← Card, Button, ErrorBox
│       │   └── NoResult.jsx        ← "Assessment not taken yet" message
│       └── hooks/
│           ├── useLatestResult.js  ← Shevat cha result backend madhun gheto
│           └── useLearningPlan.js  ← Learning plan backend madhun gheto
│
└── PROJECT_EXPLANATION.md    ← He file (tu ata vachtoy)
```

Pratyek file chya var pahilya 2-3 lines madhe lihile ahe ki te file kay karta. Viva madhe ek file open karun te vachla tari sangta yeil.

---

## Flow — data kasa firto

```
1. User website var kahi karto (udaharan: career test deto)
        ↓
2. Frontend (React) answers gola karto
        ↓
3. api.js te answers backend la pathavto  →  hyala API call mhantat
        ↓
4. Backend (Python Flask) answers gheto
        ↓
5. careers.py scoring karto — konta career kiti % match
        ↓
6. Result database (SQLite) madhe save hoto
        ↓
7. AI recommendation magitla tar ai_engine.py Gemini la vicharto,
   key nasel tar careers.py cha local logic answer deto
        ↓
8. Answer parat frontend kade yeto, screen var disto
```

Soppa shabdat: **Frontend = hotel cha waiter** (order gheto, plate aanun deto), **Backend Python = kitchen** (khara kam ikde hota), **Database = godown** (mahiti save aste).

---

## Python kuthe vaprala aani ka?

Sagli **logic** Python madhe ahe, karan logic he backend cha kam ahe:

- Career scoring aani matching (`careers.py`)
- Skill-gap calculation — konta skill ahe, konta nahi (`careers.py`)
- Roadmap banavne (`careers.py` + `career_data.py`)
- AI recommendation — Gemini call aani local fallback (`ai_engine.py`)
- Login security — password hash, token (`auth.py`)
- Database madhe save/read karne (`database.py`)
- Saglya API routes (`routes_*.py`)

## Frontend madhe JavaScript ka lagta? Python ka nahi chalat?

Browser (Chrome) fakt **JavaScript** samajto. Website screen var je dista — button, page, click — te sagla browser madhe chalta, mhanun te JavaScript/JSX madhe lihava lagta. Python browser madhe chalat nahi.

Pan ghabraycha nahi: frontend fakt **dakhavto** aani data **pathavto/gheto**. Khari calculation, database, AI — sagla Python backend madhe hota. Viva madhe he sangitla ki siranna samajta ki tula architecture samajla ahe.

React mhanje JavaScript chi library, jine website che pages components madhe banavta yetat.

---

## Roadmap, Resources aani Progress — he kay ahe?

**Roadmap mhanje 30 days cha learning plan.**
Assessment nantar je top career yeta (udaharan: Full Stack Developer), tya career
sathi 30 divsacha plan milto. Plan madhe 4 modules ahet:
Module 1 = Day 1-7, Module 2 = Day 8-14, Module 3 = Day 15-21, Module 4 = Day 22-30.
Udaharan Full Stack sathi: HTML & CSS (Day 1-7) → JavaScript (Day 8-14) →
React (Day 15-21) → Node.js & SQL (Day 22-30).

**Pratyek module madhe kay ahe? (Flow)**
1. **Topics** — tya module madhe kay-kay shikaycha tyachi list.
2. **Lecture** — "Watch Lecture" button, free course cha link (freeCodeCamp,
   Kaggle Learn, Khan Academy, official docs). Click kela ki navin tab madhe open hoto.
3. **Practice task** — shikla ki ek lahan project/task karaycha.
4. **Tick** — module complete zala ki Roadmap page varch "Mark as complete"
   checkbox tick karaycha. Tick backend database madhe save hota.
5. **Test** — "Take Test" button var 3 MCQ questions yetat. Answers submit kele
   ki checking backend Python madhe hote. 3 paiki kiman 2 barobar = pass.
   Fail zala tar parat test deta yeto (retry).

**Resources kay ahet?**
Resources page var saglya modules che free course links aani practice projects
ekach thikani distat. Course card var click kela ki course navin tab madhe open hoto.
Links `Backend/career_data.py` madhe ahet, pratyek course {title, url, source} asa.
Topics aani test questions `Backend/learning_data.py` madhe ahet.

**Progress kashachi aani kashi track hote?**
Progress mhanje plan che kiti modules complete zale aani kiti tests pass zale.
Progress % cha formula backend Python madhe ahe (`routes_learning.py`):
% = (tick kelele modules + pass tests) ÷ (ekun modules + ekun tests) × 100.
Udaharan: 4 modules paiki 1 tick + 1 test pass = 2/8 = 25%.
Progress page var modules completed, tests passed, plan days completed aani
pudcha module disto. Tick aani test score SQLite database madhe save hotat
(`progress_items` aani `test_results` tables), mhanun logout-login kela tari
progress tasach rahto. He khara tracking ahe, demo nahi.

**AI Mentor chat kay ahe?**
Navigation madhe "AI Mentor" page ahe. Student tithe prashna vicharu shakto:
"What should I study today?", "Explain my roadmap", "How should I learn React?",
"How can I prepare for internships?" Suggested question chips pan ahet.
Mentor student cha top career, missing skills, roadmap aani progress baghun
answer deto — mhanje answer personal asto, generic nahi.
`GEMINI_API_KEY` asel tar Google Gemini answer deto; key nasel tar
`Backend/mentor.py` madhil local keyword logic student chya kharya data varun
answer deto (pudcha module, lecture link, progress %). Screen var source
spashta disto: Gemini kinva local mentor logic. Chat history save hot nahi,
fakt tya session purta disto.

**Unique feature pitch (viva madhe sangayla):**
"Most career websites only suggest a career. CareerPath AI gives a full
30-day learning plan with lectures, practice tasks, module tests and progress
tracking, plus an AI Mentor that answers using the student's own roadmap and
progress. So the student knows not only which career, but exactly what to
study today."
(Mhanje: baki websites fakt career sangtat. Amchi website 30 divsacha plan,
lecture, practice, test, progress aani AI Mentor dete — student la aaj kay
shikaycha he pan kalta.)

**Website chi bhasha:** Website var dista te sagla **English** madhe ahe.
Fakt code comments aani he explanation file Roman Marathi madhe ahet,
viva preparation sathi.

**AI model add karaycha asel tar?**
1. https://aistudio.google.com/apikey varun free Gemini API key ghe.
2. Backend terminal madhe `python app.py` chya aadhi key set kar:
   PowerShell: `$env:GEMINI_API_KEY="tuzi-key-ikde"` mag `python app.py`
3. Mag AI recommendation khara Google Gemini model deto.
   Default model: `gemini-3.5-flash-lite` (halka, free-tier friendly).
4. Key nasel tar local rule-based logic recommendation deto, website thambat nahi.
   Screen var karan spashta dista: key nasel tar "No AI key is set...",
   key asun Gemini call fail zala tar "AI service could not be reached...".
5. **Troubleshooting (404 error):** Model che nav chukla kinva to model ata
   available nasel, tar Gemini API 404 deto aani website local logic var
   jate. Asha veles backend terminal madhe `python app.py` chya aadhi
   `$env:GEMINI_MODEL="barobar-model-nav"` set karun backend parat chalu kar.
6. Key konala pathvu nako, GitHub var taku nako.

---

## 2-minute viva explanation script

He path kar. Pratyek English line cha Marathi arth khali dila ahe.

**"My project is CareerPath AI, a career guidance website for students."**
(Maza project CareerPath AI ahe, student sathi career guidance website.)

**"The student gives a career assessment based on interests, activities and skills."**
(Student interests, activities aani skills var career test deto.)

**"The frontend is made in React. It only shows pages and sends data to the backend."**
(Frontend React madhe ahe. Te fakt pages dakhavta aani data backend la pathavta.)

**"The backend is made in Python using Flask. All the logic is in Python."**
(Backend Python Flask madhe ahe. Sagli logic Python madhe ahe.)

**"Python calculates career matching, skill gap and the learning roadmap."**
(Python career match %, skill gap aani roadmap calculate karto.)

**"Data is stored in SQLite database. Passwords are stored as hash, not plain text."**
(Data SQLite database madhe save hoto. Password plain nahi, hash karun save hoto.)

**"For AI recommendation, we use Google Gemini API. If the API key is not available, a local rule-based engine in Python gives the recommendation, so the website never stops."**
(AI sathi Gemini API vaprala. Key nasel tar Python cha local logic recommendation deto, website kadhi thambat nahi.)

**"The roadmap is a 30-day learning plan with 4 modules. Each module has a free lecture, a practice task, a completion tick and a 3-question test. Progress is calculated from completed modules and passed tests."**
(Roadmap mhanje 30 divsacha plan, 4 modules. Pratyek module madhe free lecture, practice task, tick aani 3 prashnancha test. Progress complete modules aani pass tests varun calculate hoto.)

**"Frontend and backend talk through APIs, in JSON format."**
(Frontend aani backend API ne boltat, JSON format madhe.)

---

## Viva madhe vicharle janare prashna

**Flask kay ahe?**
Flask he Python cha web framework ahe. Tyane backend server aani API routes banavta yetat. Amchya project madhe `app.py` Flask server start karto.

**API kay ahe?**
API mhanje frontend aani backend madhe bolaycha rasta. Udaharan: frontend `/api/login` var email-password pathavto, backend check karun answer deto.

**Database konti vaprali?**
SQLite. Ti ekach file madhe aste (`careerpath.db`), vegla server lagat nahi. Tables: users, auth_tokens, assessments, progress_items, test_results.

**Password hash ka karto?**
Database koni baghitla tari khara password disu naye mhanun. Hash mhanje password cha ek-direction code — tyapasun original password parat milat nahi. Login veli hash compare hoto.

**Login token kay ahe?**
Login zala ki backend ek secret token deto. Frontend pratyek request sobat to pathavto, mhanun backend la kalta ha konta user ahe. Database madhe token cha pan fakt hash asto.

**AI kas kam karta?**
Student chi profile aani assessment answers Gemini AI la pathavto. AI top 3 careers, match %, karan aani pudche steps deto. He `ai_engine.py` madhe ahe.

**AI key nasla tar kay hota?**
Website band padat nahi. `careers.py` madhe local rule-based engine ahe — interests aani activities la points deun scoring karto. Screen var spashta lihilela asta ki he local logic ahe, AI model nahi. Khota claim nahi.

**Career match % kasa calculate hoto?**
Pratyek interest aani activity la veglya career sathi points ahet. Student kade already aslele skills pan points detat. Saglya points chi beri mhanje match score. He `careers.py` chya `recommend_local` function madhe ahe.

**React ka vaprala?**
React ne website pages components madhe banavta yetat — pratyek page cha vegla file. Page change kartana full reload hot nahi, website fast vatte.

**Frontend madhe Python ka nahi vaprala?**
Browser fakt JavaScript chalavto, Python nahi. Mhanun screen cha bhag JavaScript madhe, aani sagli logic Python backend madhe thevli ahe.

**CORS kay ahe?**
Frontend (localhost:5173) aani backend (127.0.0.1:5000) veglya address var ahet. Browser surakshe sathi dusrya address la request block karto. CORS ne backend sangto ki "ha frontend chalel". He `app.py` madhe set kela ahe.

**Test che answers backend madhe ka check hotat?**
Correct answers fakt backend chya `learning_data.py` madhe ahet. Frontend la fakt
questions aani options pathavto, answers nahi. Mhanun student browser madhe answers
baghu shakat nahi — cheating honar nahi. Submit kele ki Python answers check karun
score aani pass/fail sangto (3 paiki kiman 2 barobar = pass).

**Progress % kasa calculate hoto?**
% = (tick kelele modules + pass tests) ÷ (ekun modules + ekun tests) × 100.
He calculation `routes_learning.py` chya `progress_summary` function madhe hota.
Tick `progress_items` table madhe, test score `test_results` table madhe save hoto.

**30 days cha plan kasa tharla?**
Pratyek career sathi 4 modules ahet. Pahile 3 modules pratyeki 7 days, shevat cha
module 9 days (project sobat). Ekun 30 days. He `learning_data.py` madhe ahe.

**AI Mentor kas kam karto?**
Student cha prashna `/api/mentor/chat` var backend la jato. Backend student cha
top career, missing skills aani progress database madhun gheto. Gemini key asel
tar ha context Gemini la pathavun answer gheto. Key nasel tar `mentor.py` madhil
local logic keyword baghun answer deto — udaharan "today" vicharla tar pudcha
incomplete module sangto. Source screen var spashta disto.

**Navin career add karaycha asel tar?**
Fakt `career_data.py` madhe ek navin entry (skills, roadmap, courses, projects) aani `learning_data.py` madhe tyache topics + test questions takayche. Baki code automatic tyala vaparto.

---

## Run karayche steps (Windows)

### 1) Backend aadhi chalu kar
VS Code madhe `Backend` folder cha terminal open kar:
```
pip install -r requirements.txt
python app.py
```
Backend `http://127.0.0.1:5000` var chalu hoil. He terminal band karu nako.

### 2) Mag frontend chalu kar
Dusra terminal open kar, `frontend` folder madhe:
```
npm install
npm run dev
```
Terminal madhe aalela link (sadharan `http://localhost:5173/`) browser madhe open kar.

> **Laptop var `npm` error aala tar** (`spawn C:\WINDOWS\system32\cmd.exe ENOENT`):
> `npm install` aivaji `npm install --ignore-scripts` kar, aani `npm run dev`
> aivaji he chalu kar: `node .\node_modules\vite\bin\vite.js`

### 3) Khara AI vapraycha asel tar (optional)
1. Free key ghe: https://aistudio.google.com/apikey (Google AI Studio)
2. Backend terminal madhe, `python app.py` chya AADHI he type kar (PowerShell):
   ```
   $env:GEMINI_API_KEY="tuzi-key-ikde"
   python app.py
   ```
3. Key nasla tari website chalte — recommendation local logic varun yeta.
4. **Key konala pathvu nako, GitHub var taku nako.**

### Band karaycha asel tar
Donhi terminal madhe **Ctrl + C** dab.
