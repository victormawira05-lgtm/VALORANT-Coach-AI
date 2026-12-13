# Seeded data so demo works without GRID API
PLAYERS = [
    {"id": 1, "name": "Kai 'Ghost' Lee", "team": "Team Nova", "role": "Duelist"},
    {"id": 2, "name": "Mia 'Viper' Chen", "team": "Team Nova", "role": "Controller"},
    {"id": 3, "name": "Alex 'Sniper' Kim", "team": "Team Nova", "role": "Sentinel"},
    {"id": 4, "name": "Leo 'Flash' Park", "team": "Team Vortex", "role": "Initiator"},
    {"id": 5, "name": "Zara 'OpQueen' Ali", "team": "Team Vortex", "role": "Duelist"},
]

MATCHES = [
    {"id": 1, "team_a": "Team Nova", "team_b": "Team Vortex", "map": "Ascent", "score": "13-9"},
    {"id": 2, "team_a": "Team Nova", "team_b": "Team Vortex", "map": "Haven", "score": "11-13"},
]

# Operator stats per player per map
OPERATOR_STATS = [
    # Zara is the main Op threat on Ascent
    {"player_id": 5, "player_name": "Zara 'OpQueen' Ali", "map": "Ascent",
     "op_pick_rate": 0.68, "first_kill_rate": 0.62, "aggression_score": 0.81,
     "preferred_angle": "A Main / Tree", "kills_per_round": 0.92},
    {"player_id": 3, "player_name": "Alex 'Sniper' Kim", "map": "Ascent",
     "op_pick_rate": 0.34, "first_kill_rate": 0.45, "aggression_score": 0.42,
     "preferred_angle": "B Main", "kills_per_round": 0.61},
    {"player_id": 1, "player_name": "Kai 'Ghost' Lee", "team": "Team Nova", "map": "Ascent",
     "op_pick_rate": 0.12, "first_kill_rate": 0.38, "aggression_score": 0.74,
     "preferred_angle": "Mid Top", "kills_per_round": 0.78},
]

# Utility usage per match - for heatmap / timeline
UTILITY = [
    {"match_id": 1, "round": 1, "player": "Mia 'Viper' Chen", "utility": "Smoke", "site": "A", "effective": True},
    {"match_id": 1, "round": 2, "player": "Mia 'Viper' Chen", "utility": "Smoke", "site": "A", "effective": True},
    {"match_id": 1, "round": 3, "player": "Leo 'Flash' Park", "utility": "Flash", "site": "B", "effective": False},
    {"match_id": 1, "round": 4, "player": "Mia 'Viper' Chen", "utility": "Smoke", "site": "A", "effective": True},
    {"match_id": 1, "round": 5, "player": "Leo 'Flash' Park", "utility": "Stun", "site": "Mid", "effective": True},
]