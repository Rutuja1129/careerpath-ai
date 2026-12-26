# CareerPath AI — Fixed Full Version (Frontend + Backend + AI)

## Kay ahe hyat
- `frontend/` — React website (Login, Sign Up, Assessment, Results, Roadmap, Progress, Profile)
- `Backend/` — Python Flask backend + SQLite database (auto-create hota)
- AI Recommendation: Google Gemini API key asla tar khara AI, nasla tar local logic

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
1. Free key ghya: https://aistudio.google.com/apikey (Google AI Studio)
2. Backend terminal madhe, `python app.py` chya AADHI he type kar (PowerShell):
   ```
   $env:GEMINI_API_KEY="tuzi-key-ikde"
   python app.py
   ```
3. Key nasla tari website chalte — AI recommendation local logic varun yeta,
   aani page var te spashta lihilela asta.
4. **Key konala pathvu nako, GitHub var taku nako.**

## Notes
- Password database madhe hash karun save hota, plain nahi.
- Database file `Backend/careerpath.db` pahilya run la auto banate.
- Login, profile, assessment result aani progress ata backend madhe save hotat.

## Code explain karayla
Code ata lahan-lahan files madhe split kela ahe — pratyek file cha ekach kam.
**PROJECT_EXPLANATION.md** vach: folder structure, flow, Python kuthe vaprala,
2-minute viva script aani viva prashna-uttara tyat ahet.
