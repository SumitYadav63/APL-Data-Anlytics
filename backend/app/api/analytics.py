from fastapi import APIRouter, HTTPException
from typing import Dict, List
from app.services.cricbuzz_service import cricbuzz_service
from app.services.analytics_service import analytics_service
from loguru import logger

router = APIRouter()

@router.get("/player/{player_id}/performance")
async def get_player_performance(player_id: str):
    """Get player performance analytics"""
    try:
        # Fetch player data from Cricbuzz
        player_data = await cricbuzz_service.get_player_career_stats(player_id)
        
        # Mock recent performances for demo
        recent_performances = [
            {"runs": 45, "wickets": 0, "strike_rate": 125},
            {"runs": 67, "wickets": 0, "strike_rate": 140},
            {"runs": 23, "wickets": 0, "strike_rate": 95},
            {"runs": 89, "wickets": 0, "strike_rate": 155},
            {"runs": 34, "wickets": 0, "strike_rate": 110},
        ]
        
        form_score = analytics_service.calculate_player_form_score(recent_performances)
        consistency_score = analytics_service.calculate_consistency_score(recent_performances)
        
        return {
            "player_id": player_id,
            "player_name": player_data.get('name', 'Unknown'),
            "form_score": round(form_score, 2),
            "consistency_score": round(consistency_score, 2),
            "recent_performances": recent_performances,
            "analysis": {
                "form_status": "Excellent" if form_score > 70 else "Good" if form_score > 50 else "Average",
                "consistency_status": "Consistent" if consistency_score > 60 else "Inconsistent"
            }
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error analyzing player performance: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/team/{team_name}/momentum")
async def get_team_momentum(team_name: str):
    """Get team momentum analysis"""
    try:
        # Mock recent results for demo
        recent_results = ["won", "won", "lost", "won", "won"]
        
        momentum_score = analytics_service.calculate_team_momentum(recent_results)
        
        return {
            "team_name": team_name,
            "momentum_score": round(momentum_score, 2),
            "recent_results": recent_results,
            "status": "Hot Streak" if momentum_score > 70 else "Good Form" if momentum_score > 50 else "Struggling"
        }
    except Exception as e:
        logger.error(f"Error calculating team momentum: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/match/predict")
async def predict_match(match_data: Dict):
    """Predict match outcome based on team statistics"""
    try:
        team1_name = match_data.get('team1')
        team2_name = match_data.get('team2')
        
        if not team1_name or not team2_name:
            raise HTTPException(status_code=400, detail="Both team names required")
        
        # Mock team stats for demo
        team1_stats = {
            "momentum_score": 65,
            "venue_advantage": 55,
            "overall_strength": 70,
            "data_quality": 75
        }
        
        team2_stats = {
            "momentum_score": 58,
            "venue_advantage": 45,
            "overall_strength": 65,
            "data_quality": 75
        }
        
        context = {
            "h2h_advantage": 5,  # Slight advantage to team1
            "venue": match_data.get('venue', 'Unknown')
        }
        
        prediction = analytics_service.predict_win_probability(
            team1_stats, 
            team2_stats, 
            context
        )
        
        return {
            "match": f"{team1_name} vs {team2_name}",
            "prediction": prediction,
            "key_insights": [
                f"{team1_name} has better recent form",
                f"{team1_name} has slight venue advantage",
                "Close contest expected"
            ]
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error predicting match: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/venue/{venue_name}/insights")
async def get_venue_insights(venue_name: str):
    """Get venue-specific insights"""
    try:
        # Mock venue data for demo
        venue_insights = {
            "venue_name": venue_name,
            "avg_first_innings_score": 165,
            "avg_second_innings_score": 158,
            "chase_success_rate": 45.5,
            "pitch_type": "Batting-friendly",
            "typical_conditions": "High-scoring venue with good bounce"
        }
        
        return venue_insights
    except Exception as e:
        logger.error(f"Error fetching venue insights: {e}")
        raise HTTPException(status_code=500, detail=str(e))
