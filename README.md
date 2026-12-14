\# VALORANT Coach AI

\### Scout smarter. Draft sharper. Win more rounds.



AI-powered scouting platform for VALORANT coaches \& analysts.

Turns 3 hours of manual VOD review into a 30-second scouting report.



!\[Demo](https://via.placeholder.com/800x400?text=VALORANT+Coach+AI+Dashboard)



\## 🎥 Demo Video

\[Watch 3-Min Demo on YouTube](PASTE\_YOUR\_YOUTUBE\_LINK\_HERE)



\## 🚀 Features



\### 1. Operator Profiler

\- Tracks Op pick-rate, first-kill %, aggression

\- Risk Score: `0.5\*Pick + 0.3\*FirstKill + 0.2\*Aggression`

\- Example: Zara 'OpQueen' Ali — \*\*68.8/100 HIGH RISK\*\* on Ascent, plays A Main / Tree



\### 2. Utility Intelligence Engine

\- Visualizes Smoke / Flash / Stun by site \& round

\- Detects predictable patterns: e.g. "A Smoke on Rounds 1, 2, 4"



\### 3. AI Match Brief Generator

\- Uses structured LLM prompt to generate 200-word coach briefing

\- Output: Attacking Tendency, Top 3 Weaknesses, Op Threat, Counter-Strategy



\### 4. Counter-Strategy Recommendations

\- Attack B, double-smoke A Main, anti-Op setup, fake A → execute B



\## 🛠️ Tech Stack

\- \*\*Backend:\*\* Python + FastAPI (PyCharm)

\- \*\*Frontend:\*\* React + TypeScript + Vite (WebStorm)

\- \*\*Database:\*\* PostgreSQL / Seeded JSON (demo)

\- \*\*AI:\*\* OpenAI GPT-4o-mini + Structured Prompt Templates



\## 🏃 How to Run



\### Backend

```bash

cd backend

pip install -r requirements.txt

uvicorn main:app --reload --port 8000

\# http://127.0.0.1:8000/docs



Frontendbashcd frontend

npm install

npm run dev

\# http://localhost:5173/🤖 JetBrains AI Workflow Story (Bonus Prize)TaskWithout AIWith Junie / AI AssistantTime SavedFastAPI endpoints2 hrs25 min75%Dashboard components3 hrs1 hr66%Scouting prompt design1 hr20 min66%Total∼6 hrs∼2 hrs66%Examples used:

Junie: "Generate FastAPI endpoints for /players, /matches, /report"AI Assistant: "Explain this Operator risk calculation and suggest improvements"AI Assistant: "Generate React component for Utility Heatmap with risk bars"AI Assistant: "Design a structured prompt for a VALORANT coach briefing"AI did not replace coaching knowledge — it accelerated implementation so we could focus on game logic, UX, and demo story.

📊 Demo Data

Seeded data for Team Nova vs Team Vortex on Ascent \& Haven.

Works offline without GRID API. Add your own match JSON to test.

🔮 Roadmap

Week 1: Live GRID esports data integrationMonth 1: VOD timestamp linking (click insight → jump to VOD)Month 3: Draft advisor — best agent comp vs opponent👨‍💻 Team

Victor Mawira — \[Your LinkedIn / GitHub]

VALORANT Coach AI — Scout smarter. Draft sharper. Win more rounds.javascript

Then push:

```powershell

git add README.md

git commit -m "Add README with JetBrains AI Workflow"

git push

