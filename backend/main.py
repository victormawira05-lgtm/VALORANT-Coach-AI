import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

from seed_data import PLAYERS, MATCHES, OPERATOR_STATS, UTILITY

load_dotenv()
app = FastAPI(title="VALORANT Coach AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def operator_risk_score(stat: dict) -> float:
    score = (
        0.5 * stat["op_pick_rate"]
        + 0.3 * stat["first_kill_rate"]
        + 0.2 * stat["aggression_score"]
    )
    return round(score * 100, 1)

def risk_label(score: float) -> str:
    if score >= 70:
        return "HIGH"
    if score >= 45:
        return "MEDIUM"
    return "LOW"

@app.get("/")
def root():
    return {"message": "VALORANT Coach AI API running"}

@app.get("/players")
def get_players():
    return PLAYERS

@app.get("/matches")
def get_matches():
    return MATCHES

@app.get("/operator-profile/{player_id}")
def get_operator_profile(player_id: int):
    stats = [s for s in OPERATOR_STATS if s["player_id"] == player_id]
    result = []
    for s in stats:
        score = operator_risk_score(s)
        result.append({**s, "risk_score": score, "risk_label": risk_label(score)})
    return result

@app.get("/operator-profile")
def get_all_operator_profiles(map: str = "Ascent"):
    stats = [s for s in OPERATOR_STATS if s["map"] == map]
    result = []
    for s in stats:
        score = operator_risk_score(s)
        tendency = "Aggressive" if s["aggression_score"] > 0.6 else "Passive"
        result.append({
            **s,
            "risk_score": score,
            "risk_label": risk_label(score),
            "tendency": tendency
        })
    return sorted(result, key=lambda x: x["risk_score"], reverse=True)

@app.get("/utility/{match_id}")
def get_utility(match_id: int):
    rows = [u for u in UTILITY if u["match_id"] == match_id]
    by_site = {}
    for r in rows:
        by_site[r["site"]] = by_site.get(r["site"], 0) + 1
    return {"rounds": rows, "by_site": by_site}

class BriefRequest(BaseModel):
    team: str = "Team Vortex"
    map: str = "Ascent"

BRIEF_PROMPT = """
You are a VALORANT head coach.
Given this JSON of {team} on {map}:
{data}
Return:
1. Attacking Tendency (2 bullets)
2. Top 3 Weaknesses
3. Operator Threat Level
4. Recommended Counter-Strategy
Keep it under 200 words, coach tone.
"""

def fallback_brief(req: BriefRequest):
    return f"""
**{req.team} on {req.map} - Scouting Brief**

1. **Attacking Tendency**
   - Heavy A-side default, slow Mid control
   - Relies on Operator to get first pick, then executes

2. **Top 3 Weaknesses**
   - Predictable A Smoke timing (rounds 1,2,4)
   - Weak B retake when Op is down
   - Over-rotates after first kill

3. **Operator Threat Level: HIGH (68.8/100)**
   - Zara 'OpQueen' Ali: 68% Op pick rate, plays A Main / Tree, Aggressive

4. **Counter-Strategy**
   - Deny Op angle with smokes, punish with B executes
"""

@app.post("/report")
def generate_report(req: BriefRequest):
    data = [s for s in OPERATOR_STATS if s["map"] == req.map]
    prompt = BRIEF_PROMPT.format(team=req.team, map=req.map, data=data)
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            res = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )
            brief = res.choices[0].message.content
        except Exception as e:
            brief = f"AI error, using fallback: {e}\n\n" + fallback_brief(req)
    else:
        brief = fallback_brief(req)
    counters = [
        "Attack B Site early - Vortex over-rotates to A to support Op.",
        "Use double-smoke on A Main to deny Op angle.",
        "Anti-Op setup: Jett dash + Sova dart on Tree before peek.",
        "Force Op to reposition: fake A, execute B on rounds 3-5."
    ]
    return {
        "team": req.team,
        "map": req.map,
        "brief": brief,
        "counters": counters,
        "prompt_used": prompt
    }