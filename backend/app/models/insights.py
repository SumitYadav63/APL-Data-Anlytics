from pydantic import BaseModel
from typing import List, Optional, Dict

class AIInsight(BaseModel):
    insight_type: str  # "prediction", "analysis", "narrative", "recommendation"
    title: str
    content: str
    confidence: float  # 0-1
    supporting_data: Optional[Dict] = None
    timestamp: str

class MatchNarrative(BaseModel):
    match_id: str
    summary: str
    key_moments: List[str]
    turning_points: List[str]
    player_highlights: List[Dict]
    ai_commentary: str

class PlayerInsight(BaseModel):
    player_id: str
    player_name: str
    form_analysis: str
    strengths: List[str]
    weaknesses: List[str]
    matchup_insights: Optional[Dict] = None
    prediction: str
    confidence: float

class TeamComparison(BaseModel):
    team1: str
    team2: str
    head_to_head: Dict
    strengths_comparison: Dict
    venue_advantage: str
    predicted_winner: str
    reasoning: str
    confidence: float
