import { useEffect, useState } from "react";

const API = "http://127.0.0.1:8000";

type OperatorStat = {
  player_id: number;
  player_name: string;
  map: string;
  op_pick_rate: number;
  first_kill_rate: number;
  aggression_score: number;
  preferred_angle: string;
  kills_per_round: number;
  risk_score: number;
  risk_label: string;
  tendency: string;
};

type Report = {
  team: string;
  map: string;
  brief: string;
  counters: string[];
};

export default function App() {
  const [ops, setOps] = useState<OperatorStat[]>([]);
  const [utility, setUtility] = useState<any>(null);
  const [report, setReport] = useState<Report | null>(null);
  const [loading, setLoading] = useState(false);
  const [map, setMap] = useState("Ascent");

  useEffect(() => {
    fetch(`${API}/operator-profile?map=${map}`)
      .then((r) => r.json())
      .then(setOps);
    fetch(`${API}/utility/1`)
      .then((r) => r.json())
      .then(setUtility);
  }, [map]);

  const generateBrief = async () => {
    setLoading(true);
    const res = await fetch(`${API}/report`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ team: "Team Vortex", map }),
    });
    const data = await res.json();
    setReport(data);
    setLoading(false);
  };

  return (
    <div style={{ fontFamily: "Arial", background: "#0f1923", color: "white", minHeight: "100vh", padding: 24 }}>
      {/* HEADER */}
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <div>
          <h1 style={{ color: "#ff4655", margin: 0 }}>VALORANT Coach AI</h1>
          <p style={{ color: "#ccc", margin: 4 }}>Scout smarter. Draft sharper. Win more rounds.</p>
        </div>
        <div>
          <select value={map} onChange={(e) => setMap(e.target.value)} style={{ padding: 10, fontSize: 16, borderRadius: 8 }}>
            <option>Ascent</option>
            <option>Haven</option>
          </select>
        </div>
      </div>

      {/* OPERATOR PROFILER */}
      <h2>🎯 Operator Profiler — {map}</h2>
      <div style={{ display: "flex", gap: 16, flexWrap: "wrap" }}>
        {ops.map((op) => (
          <div key={op.player_id} style={{ background: "#1a2634", padding: 20, borderRadius: 12, width: 300, border: op.risk_label === "HIGH" ? "2px solid #ff4655" : "1px solid #333" }}>
            <h3 style={{ margin: 0 }}>{op.player_name}</h3>
            <p style={{ color: "#aaa", margin: "4px 0" }}>{op.preferred_angle} • {op.tendency}</p>
            <div style={{ fontSize: 36, fontWeight: "bold", color: op.risk_label === "HIGH" ? "#ff4655" : "#00ff88" }}>
              {op.risk_score} / 100
            </div>
            <div style={{ background: "#ff4655", color: "white", display: "inline-block", padding: "4px 12px", borderRadius: 20, fontSize: 12, fontWeight: "bold" }}>
              {op.risk_label} RISK
            </div>
            <div style={{ marginTop: 12, fontSize: 14, color: "#ddd" }}>
              <div>Op Pick Rate: {(op.op_pick_rate * 100).toFixed(0)}%</div>
              <div>First Kill Rate: {(op.first_kill_rate * 100).toFixed(0)}%</div>
              <div>Aggression: {(op.aggression_score * 100).toFixed(0)}%</div>
              <div>Kills/Round: {op.kills_per_round}</div>
            </div>
            {/* Risk Bar */}
            <div style={{ background: "#333", height: 10, borderRadius: 5, marginTop: 12, overflow: "hidden" }}>
              <div style={{ width: `${op.risk_score}%`, background: op.risk_label === "HIGH" ? "#ff4655" : "#00ff88", height: "100%" }} />
            </div>
          </div>
        ))}
      </div>

      {/* UTILITY */}
      <h2 style={{ marginTop: 32 }}>💨 Utility Intelligence — Match 1</h2>
      <div style={{ background: "#1a2634", padding: 20, borderRadius: 12 }}>
        {utility && (
          <>
            <div style={{ display: "flex", gap: 16 }}>
              {Object.entries(utility.by_site).map(([site, count]: any) => (
                <div key={site} style={{ background: "#0f1923", padding: 16, borderRadius: 8, textAlign: "center", minWidth: 100 }}>
                  <div style={{ fontSize: 28, fontWeight: "bold" }}>{count}</div>
                  <div>Site {site}</div>
                </div>
              ))}
            </div>
            <p style={{ color: "#ffcc00", marginTop: 16 }}>
              ⚠️ Pattern Detected: Heavy A Smoke usage on Rounds 1, 2, 4 — Predictable!
            </p>
            <div>
              {utility.rounds.map((r: any, i: number) => (
                <div key={i} style={{ fontSize: 14, color: "#ccc", padding: "4px 0", borderBottom: "1px solid #333" }}>
                  Round {r.round} — {r.player} — {r.utility} on {r.site} — {r.effective ? "✅ Effective" : "❌ Failed"}
                </div>
              ))}
            </div>
          </>
        )}
      </div>

      {/* AI BRIEF */}
      <h2 style={{ marginTop: 32 }}>🤖 AI Match Brief Generator</h2>
      <button onClick={generateBrief} disabled={loading} style={{ background: "#ff4655", color: "white", border: "none", padding: "14px 28px", fontSize: 16, fontWeight: "bold", borderRadius: 8, cursor: "pointer" }}>
        {loading ? "Generating..." : "Generate Scouting Report"}
      </button>

      {report && (
        <div style={{ background: "#1a2634", padding: 24, borderRadius: 12, marginTop: 16 }}>
          <h3>{report.team} on {report.map}</h3>
          <pre style={{ whiteSpace: "pre-wrap", fontFamily: "Arial", color: "#ddd", lineHeight: 1.6 }}>{report.brief}</pre>
          <h3>🛡️ Counter-Strategy Recommendations</h3>
          <ul>
            {report.counters.map((c, i) => (
              <li key={i} style={{ marginBottom: 8 }}>{c}</li>
            ))}
          </ul>
        </div>
      )}

      <p style={{ textAlign: "center", color: "#666", marginTop: 40 }}>
        Built with FastAPI + React + JetBrains Junie • VALORANT Coach AI
      </p>
    </div>
  );
}