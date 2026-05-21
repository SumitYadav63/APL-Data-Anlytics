from pydantic import BaseModel
from typing import Optional, List, Dict

class PlayerPerformance(BaseModel):
    player_id: str
    player_name: str
    matches_played: int
    batting_avg: Optional[float] = None
    strike_rate: Optional[float] = None
    bowling_avg: Optional[float] = None
    economy_rate: Optional[float] = None
    form_score: float  # 0-100
    consistency_score: float  # 0-100
    recent_performances: List[Dict]

class TeamAnalytics(BaseModel):
    team_name: str
    win_rate: float
    venue_advantage: Optional[float] = None
    powerplay_efficiency: Optional[float] = None
    death_overs_performance: Optional[float] = None
    chase_success_rate: Optional[float] = None
    defend_success_rate: Optional[float] = None
    momentum_score: float  # 0-100

class VenueInsights(BaseModel):
    venue_name: str
    avg_first_innings_score: Optional[float] = None
    avg_second_innings_score: Optional[float] = None
    chase_success_rate: Optional[float] = None
    pitch_type: Optional[str] = None
    boundary_dimensions: Optional[Dict] = None

class MatchPrediction(BaseModel):
    match_id: str
    team1: str
    team2: str
    team1_win_probability: float
    team2_win_probability: float
    confidence_score: float
    key_factors: List[str]
    predicted_score_range: Optional[Dict] = None
