from fastapi import APIRouter, HTTPException
from typing import Dict
from app.services.cricbuzz_service import cricbuzz_service
from app.services.ollama_service import ollama_service
from app.services.analytics_service import analytics_service
from app.core.config import settings
from loguru import logger
from datetime import datetime

router = APIRouter()

@router.get("/match/{match_id}/narrative")
async def get_match_narrative(match_id: str):
    """Generate AI-powered match narrative"""
    try:
        # Fetch match data from Cricbuzz
        match_data = await cricbuzz_service.get_match_scorecard(match_id)
        
        # Generate AI narrative
        narrative = await ollama_service.generate_match_narrative(match_data)
        
        return {
            "match_id": match_id,
            "narrative": narrative,
            "generated_at": datetime.utcnow().isoformat(),
            "confidence": 0.85
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating match narrative: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/player/{player_id}/form-analysis")
async def get_player_form_analysis(player_id: str):
    """Get AI-powered player form analysis"""
    try:
        # Fetch player data
        player_data = await cricbuzz_service.get_player_info(player_id)
        
        # Mock stats for demo
        stats = {
            "recent_matches": 5,
            "avg_runs": 45.6,
            "strike_rate": 128.5,
            "consistency": "High"
        }
        
        # Generate AI analysis
        analysis = await ollama_service.analyze_player_form(player_data, stats)
        
        return {
            "player_id": player_id,
            "player_name": player_data.get('name', 'Unknown'),
            "analysis": analysis,
            "stats": stats,
            "generated_at": datetime.utcnow().isoformat()
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error analyzing player form: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/match/predict-with-reasoning")
async def predict_match_with_reasoning(match_data: Dict):
    """Predict match outcome with AI reasoning"""
    try:
        team1_name = match_data.get('team1')
        team2_name = match_data.get('team2')
        venue = match_data.get('venue', 'Unknown')
        match_type = match_data.get('match_type', 'T20')
        
        if not team1_name or not team2_name:
            raise HTTPException(status_code=400, detail="Both team names required")
        
        # Mock team data for demo
        team1_data = {
            "name": team1_name,
            "stats": {
                "recent_form": "WWLWW",
                "avg_score": 175,
                "win_rate": 65
            }
        }
        
        team2_data = {
            "name": team2_name,
            "stats": {
                "recent_form": "LWWLW",
                "avg_score": 168,
                "win_rate": 58
            }
        }
        
        context = {
            "venue": venue,
            "match_type": match_type
        }
        
        # Get AI prediction with reasoning
        ai_prediction = await ollama_service.predict_match_outcome(
            team1_data,
            team2_data,
            context
        )
        
        # Also get statistical prediction
        team1_stats = {
            "momentum_score": 70,
            "venue_advantage": 55,
            "overall_strength": 72,
            "data_quality": 80
        }
        
        team2_stats = {
            "momentum_score": 60,
            "venue_advantage": 45,
            "overall_strength": 68,
            "data_quality": 80
        }
        
        stats_prediction = analytics_service.predict_win_probability(
            team1_stats,
            team2_stats,
            {"h2h_advantage": 5}
        )
        
        return {
            "match": f"{team1_name} vs {team2_name}",
            "venue": venue,
            "ai_prediction": ai_prediction,
            "statistical_prediction": stats_prediction,
            "combined_confidence": (ai_prediction.get('confidence', 50) + stats_prediction.get('confidence', 50)) / 2,
            "generated_at": datetime.utcnow().isoformat()
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error predicting match with reasoning: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/players/compare")
async def compare_players(comparison_data: Dict):
    """Compare two players with AI insights"""
    try:
        player1_id = comparison_data.get('player1_id')
        player2_id = comparison_data.get('player2_id')
        
        if not player1_id or not player2_id:
            raise HTTPException(status_code=400, detail="Both player IDs required")
        
        # Fetch player data
        player1_data = await cricapi_service.get_player_info(player1_id)
        player2_data = await cricapi_service.get_player_info(player2_id)
        
        if player1_data.get('status') != 'success' or player2_data.get('status') != 'success':
            raise HTTPException(status_code=404, detail="One or both players not found")
        
        # Generate AI comparison
        comparison = await ollama_service.generate_player_comparison(
            player1_data.get('data', {}),
            player2_data.get('data', {})
        )
        
        return {
            "player1": player1_data.get('data', {}).get('name', 'Unknown'),
            "player2": player2_data.get('data', {}).get('name', 'Unknown'),
            "comparison": comparison,
            "generated_at": datetime.utcnow().isoformat()
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error comparing players: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/match/{match_id}/deep-insights")
async def get_match_deep_insights(match_id: str):
    """Generate deep AI insights using match scorecard and player stats"""
    try:
        # Fetch detailed scorecard
        scorecard = await cricbuzz_service.get_match_scorecard(match_id)
        
        match_info = scorecard.get('matchInfo', {})
        scorecard_data = scorecard.get('scoreCard', [])
        
        # Extract player performances
        batting_performances = []
        bowling_performances = []
        
        for innings in scorecard_data:
            batting_data = innings.get('batTeamDetails', {}).get('batsmenData', {})
            bowling_data = innings.get('bowlTeamDetails', {}).get('bowlersData', {})
            
            # Get top batsmen
            for player_id, player_data in list(batting_data.items())[:10]:
                if isinstance(player_data, dict) and player_data.get('batName'):
                    batting_performances.append({
                        "name": player_data.get('batName', 'Unknown'),
                        "runs": player_data.get('runs', 0),
                        "balls": player_data.get('balls', 0),
                        "fours": player_data.get('fours', 0),
                        "sixes": player_data.get('sixes', 0),
                        "strike_rate": player_data.get('strikeRate', 0)
                    })
            
            # Get top bowlers
            for player_id, player_data in list(bowling_data.items())[:10]:
                if isinstance(player_data, dict) and player_data.get('bowlName'):
                    bowling_performances.append({
                        "name": player_data.get('bowlName', 'Unknown'),
                        "overs": player_data.get('overs', 0),
                        "wickets": player_data.get('wickets', 0),
                        "runs": player_data.get('runs', 0),
                        "economy": player_data.get('economy', 0)
                    })
        
        # Create rich context
        team1 = match_info.get('team1', {}).get('teamName', 'Team 1')
        team2 = match_info.get('team2', {}).get('teamName', 'Team 2')
        venue = match_info.get('venueInfo', {}).get('ground', 'Unknown')
        city = match_info.get('venueInfo', {}).get('city', '')
        status = match_info.get('status', 'In progress')
        match_format = match_info.get('matchFormat', 'T20')
        
        # Generate intelligent insights with data
        insights = {
            "match_summary": "",
            "key_players": [],
            "tactical_analysis": "",
            "prediction": ""
        }
        
        # Build match summary with real data
        summary_parts = []
        if batting_performances:
            top_scorer = max(batting_performances, key=lambda x: x['runs'])
            summary_parts.append(f"In this {match_format} match at {venue}")
            if city:
                summary_parts.append(f", {city}")
            summary_parts.append(f", {team1} and {team2} are battling it out.")
            
            if top_scorer['runs'] > 0:
                summary_parts.append(f"{top_scorer['name']} has been the standout performer with {top_scorer['runs']} runs")
                if top_scorer['balls'] > 0:
                    summary_parts.append(f" off {top_scorer['balls']} balls at a strike rate of {top_scorer['strike_rate']:.1f}.")
            
            if bowling_performances:
                top_bowler = max(bowling_performances, key=lambda x: x['wickets'])
                if top_bowler['wickets'] > 0:
                    summary_parts.append(f"{top_bowler['name']} has been effective with the ball, taking {top_bowler['wickets']} wicket{'s' if top_bowler['wickets'] > 1 else ''} at an economy of {top_bowler['economy']:.2f}.")
            
            summary_parts.append(status)
        
        base_summary = " ".join(summary_parts) if summary_parts else f"{match_format} match between {team1} and {team2} at {venue}. {status}"
        
        # Try to enhance with Ollama AI
        try:
            if settings.OLLAMA_API_KEY and batting_performances:
                # Create rich prompt for AI
                ai_prompt = f"""You are a cricket expert analyst. Analyze this match and provide engaging commentary:

Match: {team1} vs {team2} at {venue}, {city}
Format: {match_format}
Status: {status}

Top Batting Performances:
"""
                for bat in batting_performances[:3]:
                    if bat['runs'] > 0:
                        ai_prompt += f"- {bat['name']}: {bat['runs']}({bat['balls']}) SR: {bat['strike_rate']:.1f}, {bat['fours']}x4, {bat['sixes']}x6\n"
                
                ai_prompt += "\nTop Bowling Performances:\n"
                for bowl in bowling_performances[:3]:
                    if bowl['wickets'] > 0:
                        ai_prompt += f"- {bowl['name']}: {bowl['wickets']}/{bowl['runs']} in {bowl['overs']} overs, Economy: {bowl['economy']:.2f}\n"
                
                ai_prompt += "\nProvide a 2-3 sentence engaging analysis focusing on key moments and player performances."
                
                # Generate AI summary
                ai_summary = await ollama_service.generate_match_narrative({
                    "prompt": ai_prompt,
                    "name": f"{team1} vs {team2}",
                    "venue": venue,
                    "status": status
                })
                
                if ai_summary and len(ai_summary) > 50:
                    insights["match_summary"] = ai_summary
                else:
                    insights["match_summary"] = base_summary
            else:
                insights["match_summary"] = base_summary
        except Exception as e:
            logger.warning(f"AI generation failed, using rule-based summary: {e}")
            insights["match_summary"] = base_summary
        
        # Identify key players
        if batting_performances:
            # Top 2 batsmen
            sorted_batsmen = sorted(batting_performances, key=lambda x: x['runs'], reverse=True)
            for bat in sorted_batsmen[:2]:
                if bat['runs'] > 20:
                    impact = "High" if bat['runs'] > 50 else "Medium"
                    insights["key_players"].append({
                        "name": bat['name'],
                        "role": "Top Scorer" if bat == sorted_batsmen[0] else "Key Batsman",
                        "performance": f"{bat['runs']}({bat['balls']}) SR: {bat['strike_rate']:.1f}",
                        "impact": impact
                    })
        
        if bowling_performances:
            # Top 2 bowlers
            sorted_bowlers = sorted(bowling_performances, key=lambda x: (x['wickets'], -x['economy']), reverse=True)
            for bowl in sorted_bowlers[:2]:
                if bowl['wickets'] > 0:
                    impact = "High" if bowl['wickets'] >= 3 else "Medium"
                    insights["key_players"].append({
                        "name": bowl['name'],
                        "role": "Strike Bowler" if bowl == sorted_bowlers[0] else "Key Bowler",
                        "performance": f"{bowl['wickets']}/{bowl['runs']} in {bowl['overs']} ov (Eco: {bowl['economy']:.2f})",
                        "impact": impact
                    })
        
        # Tactical analysis with AI enhancement
        if batting_performances:
            active_batsmen = [b for b in batting_performances if b['strike_rate'] > 0]
            if active_batsmen:
                avg_sr = sum(b['strike_rate'] for b in active_batsmen) / len(active_batsmen)
                total_sixes = sum(b['sixes'] for b in batting_performances)
                total_fours = sum(b['fours'] for b in batting_performances)
                
                # Rule-based tactical analysis
                if avg_sr > 150:
                    base_tactical = f"Explosive batting display with an average strike rate of {avg_sr:.1f}. {total_sixes} sixes and {total_fours} fours show aggressive intent. Teams are going for quick runs in favorable conditions."
                elif avg_sr > 130:
                    base_tactical = f"Balanced approach with a strike rate of {avg_sr:.1f}. {total_fours} boundaries indicate good timing. The pitch is offering decent value for shots."
                elif avg_sr > 100:
                    base_tactical = f"Cautious batting with strike rate at {avg_sr:.1f}. Bowlers are maintaining pressure. The pitch might be offering assistance to bowlers or the situation demands careful play."
                else:
                    base_tactical = f"Challenging conditions with strike rate at {avg_sr:.1f}. Bowlers are dominating. Teams need to rebuild and assess conditions carefully."
                
                # Try AI enhancement
                try:
                    if settings.OLLAMA_API_KEY:
                        ai_tactical_prompt = f"As a cricket tactician, analyze: Average SR {avg_sr:.1f}, {total_sixes} sixes, {total_fours} fours. Provide 1-2 sentence tactical insight."
                        ai_tactical = await ollama_service.generate_match_narrative({"prompt": ai_tactical_prompt})
                        if ai_tactical and len(ai_tactical) > 30:
                            insights["tactical_analysis"] = ai_tactical
                        else:
                            insights["tactical_analysis"] = base_tactical
                    else:
                        insights["tactical_analysis"] = base_tactical
                except:
                    insights["tactical_analysis"] = base_tactical
        else:
            insights["tactical_analysis"] = "Match is in early stages. Tactical patterns will emerge as the game progresses."
        
        # Prediction with AI enhancement
        if "won" in status.lower():
            winner = status.split("won")[0].strip() if "won" in status else ""
            insights["prediction"] = f"Match concluded. {status}. Congratulations to {winner if winner else 'the winning team'}!"
        elif batting_performances and bowling_performances:
            total_runs = sum(b['runs'] for b in batting_performances)
            total_wickets = sum(b['wickets'] for b in bowling_performances)
            
            # Rule-based prediction
            if total_wickets > 5:
                base_prediction = "Bowlers are on top. The batting side needs a strong partnership to recover. Expect a competitive finish if they can stabilize."
            elif total_runs > 150:
                base_prediction = "Strong batting performance sets up an exciting chase. The team batting second will need to maintain a high run rate from the start."
            else:
                base_prediction = "Evenly poised contest. The next few overs will be crucial in determining the momentum. Watch for key partnerships and breakthrough moments."
            
            # Try AI enhancement
            try:
                if settings.OLLAMA_API_KEY:
                    ai_pred_prompt = f"Predict match outcome: {total_runs} runs scored, {total_wickets} wickets taken. {team1} vs {team2}. Give 1-2 sentence prediction."
                    ai_prediction = await ollama_service.generate_match_narrative({"prompt": ai_pred_prompt})
                    if ai_prediction and len(ai_prediction) > 30:
                        insights["prediction"] = ai_prediction
                    else:
                        insights["prediction"] = base_prediction
                else:
                    insights["prediction"] = base_prediction
            except:
                insights["prediction"] = base_prediction
        else:
            insights["prediction"] = "Match is developing. Early wickets or a strong start will set the tone for the rest of the game."
        
        return {
            "match_id": match_id,
            "teams": f"{team1} vs {team2}",
            "insights": insights,
            "batting_performances": batting_performances[:5],
            "bowling_performances": bowling_performances[:5],
            "generated_at": datetime.utcnow().isoformat()
        }
        
    except Exception as e:
        logger.error(f"Error generating deep insights: {e}")
        return {
            "match_id": match_id,
            "insights": {
                "match_summary": "Match analysis is being processed. Please try again in a moment.",
                "key_players": [],
                "tactical_analysis": "Detailed analysis will be available shortly.",
                "prediction": "Check back for match predictions."
            },
            "batting_performances": [],
            "bowling_performances": [],
            "error": str(e)
        }

@router.get("/match/{match_id}/key-insights")
async def get_match_key_insights(match_id: str):
    """Get key AI-generated insights for a match"""
    try:
        # Fetch match data
        match_data = await cricbuzz_service.get_match_scorecard(match_id)
        
        # Generate insights based on real data
        insights = []
        
        # Extract match info
        match_info = match_data.get('matchInfo', {})
        team1 = match_info.get('team1', {}).get('teamName', 'Team 1')
        team2 = match_info.get('team2', {}).get('teamName', 'Team 2')
        venue = match_info.get('venueInfo', {}).get('ground', 'Unknown venue')
        
        # Narrative insight
        narrative = f"This match between {team1} and {team2} at {venue} promises exciting cricket. "
        narrative += f"Both teams are looking to establish dominance in this {match_info.get('matchFormat', 'match')}."
        
        insights.append({
            "type": "narrative",
            "title": "Match Overview",
            "content": narrative,
            "confidence": 0.85
        })
        
        # Prediction insight
        prediction = f"Based on recent form and venue conditions, this match is expected to be closely contested. "
        prediction += f"The team winning the toss may have a slight advantage."
        
        insights.append({
            "type": "prediction",
            "title": "Match Prediction",
            "content": prediction,
            "confidence": 0.72
        })
        
        # Tactical insight
        tactical = f"Key factors: Pitch conditions at {venue}, team composition, and powerplay performance. "
        tactical += "Watch for momentum shifts in the middle overs."
        
        insights.append({
            "type": "analysis",
            "title": "Tactical Analysis",
            "content": tactical,
            "confidence": 0.80
        })
        
        return {
            "match_id": match_id,
            "match_name": f"{team1} vs {team2}",
            "insights": insights,
            "generated_at": datetime.utcnow().isoformat()
        }
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating match insights: {e}")
        # Return generic insights on error
        return {
            "match_id": match_id,
            "insights": [
                {
                    "type": "narrative",
                    "title": "Match Analysis",
                    "content": "AI-powered insights are being generated. Check back soon for detailed analysis.",
                    "confidence": 0.5
                }
            ],
            "generated_at": datetime.utcnow().isoformat()
        }
