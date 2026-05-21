import httpx
from typing import Dict, List, Optional
from app.core.config import settings
from loguru import logger
import json

class OllamaService:
    """Service for AI reasoning using Ollama Cloud (DeepSeek-v4-flash)"""
    
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.api_key = settings.OLLAMA_API_KEY
        self.model = settings.OLLAMA_MODEL
        self.client = httpx.AsyncClient(timeout=60.0)
    
    async def _make_request(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        """Make request to Ollama Cloud API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            payload = {
                "model": self.model,
                "messages": messages,
                "stream": False
            }
            
            response = await self.client.post(
                f"{self.base_url}/api/chat",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            result = response.json()
            return result.get("message", {}).get("content", "")
        except httpx.HTTPError as e:
            logger.error(f"Ollama API request failed: {e}")
            raise Exception(f"Failed to get AI response: {str(e)}")
    
    async def generate_match_narrative(self, match_data: Dict) -> str:
        """Generate natural language match narrative"""
        system_prompt = """You are an expert cricket analyst and commentator. 
        Generate engaging, insightful match narratives based on statistics.
        Be concise, accurate, and fan-friendly. Focus on key insights."""
        
        prompt = f"""Analyze this cricket match data and generate a compelling narrative:

Match: {match_data.get('name', 'Unknown')}
Status: {match_data.get('status', 'Unknown')}
Venue: {match_data.get('venue', 'Unknown')}
Teams: {', '.join(match_data.get('teams', []))}

Generate a 3-4 sentence narrative highlighting:
1. Match context and significance
2. Current situation or result
3. Key factors or turning points
4. What fans should watch for

Keep it engaging and insightful."""
        
        return await self._make_request(prompt, system_prompt)
    
    async def analyze_player_form(self, player_data: Dict, stats: Dict) -> str:
        """Analyze player form and generate insights"""
        system_prompt = """You are a cricket statistics expert. 
        Analyze player performance data and provide actionable insights.
        Focus on trends, strengths, and areas of concern."""
        
        prompt = f"""Analyze this player's recent form:

Player: {player_data.get('name', 'Unknown')}
Role: {player_data.get('role', 'Unknown')}
Batting Style: {player_data.get('battingStyle', 'Unknown')}
Bowling Style: {player_data.get('bowlingStyle', 'Unknown')}

Recent Statistics:
{json.dumps(stats, indent=2)}

Provide:
1. Form assessment (2-3 sentences)
2. Key strengths
3. Areas of concern
4. Prediction for next match

Be specific and data-driven."""
        
        return await self._make_request(prompt, system_prompt)
    
    async def predict_match_outcome(self, team1_data: Dict, team2_data: Dict, context: Dict) -> Dict:
        """Predict match outcome with reasoning"""
        system_prompt = """You are a cricket prediction expert.
        Analyze team data and provide win probability predictions.
        Base predictions on statistics, not speculation.
        Provide clear reasoning for your predictions."""
        
        prompt = f"""Predict the outcome of this cricket match:

Team 1: {team1_data.get('name', 'Unknown')}
Team 2: {team2_data.get('name', 'Unknown')}

Context:
Venue: {context.get('venue', 'Unknown')}
Match Type: {context.get('match_type', 'Unknown')}

Team 1 Stats: {json.dumps(team1_data.get('stats', {}), indent=2)}
Team 2 Stats: {json.dumps(team2_data.get('stats', {}), indent=2)}

Provide your analysis in this JSON format:
{{
    "team1_win_probability": <0-100>,
    "team2_win_probability": <0-100>,
    "confidence": <0-100>,
    "key_factors": ["factor1", "factor2", "factor3"],
    "reasoning": "2-3 sentence explanation"
}}

Be objective and data-driven."""
        
        response = await self._make_request(prompt, system_prompt)
        
        # Parse JSON response
        try:
            # Extract JSON from response
            start = response.find('{')
            end = response.rfind('}') + 1
            if start != -1 and end > start:
                json_str = response[start:end]
                return json.loads(json_str)
        except:
            pass
        
        # Fallback if parsing fails
        return {
            "team1_win_probability": 50,
            "team2_win_probability": 50,
            "confidence": 30,
            "key_factors": ["Insufficient data"],
            "reasoning": response[:200]
        }
    
    async def generate_player_comparison(self, player1: Dict, player2: Dict) -> str:
        """Compare two players"""
        system_prompt = """You are a cricket analyst specializing in player comparisons.
        Provide balanced, insightful comparisons based on statistics and playing style."""
        
        prompt = f"""Compare these two cricket players:

Player 1: {player1.get('name', 'Unknown')}
- Role: {player1.get('role', 'Unknown')}
- Batting: {player1.get('battingStyle', 'Unknown')}
- Bowling: {player1.get('bowlingStyle', 'Unknown')}

Player 2: {player2.get('name', 'Unknown')}
- Role: {player2.get('role', 'Unknown')}
- Batting: {player2.get('battingStyle', 'Unknown')}
- Bowling: {player2.get('bowlingStyle', 'Unknown')}

Provide:
1. Strengths comparison
2. Playing style differences
3. Situational advantages
4. Overall assessment

Keep it concise (4-5 sentences)."""
        
        return await self._make_request(prompt, system_prompt)
    
    async def explain_prediction(self, prediction_data: Dict) -> str:
        """Generate explainable AI reasoning for predictions"""
        system_prompt = """You are an AI explainability expert for cricket analytics.
        Translate complex predictions into simple, understandable explanations."""
        
        prompt = f"""Explain this cricket prediction in simple terms:

Prediction Data:
{json.dumps(prediction_data, indent=2)}

Provide a clear, fan-friendly explanation of:
1. What the prediction means
2. Why this prediction was made
3. Key factors influencing it
4. Confidence level interpretation

Use simple language, avoid jargon. 3-4 sentences."""
        
        return await self._make_request(prompt, system_prompt)
    
    async def close(self):
        """Close HTTP client"""
        await self.client.aclose()

# Singleton instance
ollama_service = OllamaService()
