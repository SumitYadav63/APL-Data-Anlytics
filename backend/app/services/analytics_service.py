from typing import Dict, List, Optional
from datetime import datetime
import statistics
from loguru import logger

class AnalyticsService:
    """Service for cricket analytics and statistical calculations"""
    
    def calculate_player_form_score(self, recent_performances: List[Dict]) -> float:
        """Calculate player form score (0-100) based on recent performances"""
        if not recent_performances:
            return 50.0
        
        try:
            # Weight recent matches more heavily
            weights = [1.5, 1.3, 1.2, 1.1, 1.0]
            scores = []
            
            for i, perf in enumerate(recent_performances[:5]):
                weight = weights[i] if i < len(weights) else 1.0
                
                # Calculate performance score based on runs, wickets, strike rate
                runs = perf.get('runs', 0)
                wickets = perf.get('wickets', 0)
                strike_rate = perf.get('strike_rate', 100)
                
                # Normalize to 0-100 scale
                batting_score = min(runs / 50 * 50, 50)  # Max 50 points for batting
                bowling_score = min(wickets * 10, 30)  # Max 30 points for bowling
                sr_bonus = (strike_rate - 100) / 10 if strike_rate > 100 else 0
                
                match_score = batting_score + bowling_score + sr_bonus
                scores.append(match_score * weight)
            
            # Calculate weighted average
            total_weight = sum(weights[:len(scores)])
            form_score = sum(scores) / total_weight if total_weight > 0 else 50.0
            
            return min(max(form_score, 0), 100)
        except Exception as e:
            logger.error(f"Error calculating form score: {e}")
            return 50.0
    
    def calculate_consistency_score(self, performances: List[Dict]) -> float:
        """Calculate consistency score based on performance variance"""
        if len(performances) < 3:
            return 50.0
        
        try:
            scores = []
            for perf in performances:
                runs = perf.get('runs', 0)
                wickets = perf.get('wickets', 0)
                score = runs + (wickets * 20)
                scores.append(score)
            
            # Lower standard deviation = higher consistency
            mean_score = statistics.mean(scores)
            std_dev = statistics.stdev(scores) if len(scores) > 1 else 0
            
            # Normalize: high mean and low std_dev = high consistency
            if mean_score == 0:
                return 50.0
            
            consistency = (mean_score / (std_dev + 1)) * 10
            return min(max(consistency, 0), 100)
        except Exception as e:
            logger.error(f"Error calculating consistency: {e}")
            return 50.0
    
    def calculate_team_momentum(self, recent_results: List[str]) -> float:
        """Calculate team momentum score (0-100) based on recent results"""
        if not recent_results:
            return 50.0
        
        try:
            # Weight recent matches more
            weights = [2.0, 1.5, 1.2, 1.0, 0.8]
            momentum = 0
            
            for i, result in enumerate(recent_results[:5]):
                weight = weights[i] if i < len(weights) else 0.5
                if result.lower() == 'won':
                    momentum += 20 * weight
                elif result.lower() == 'lost':
                    momentum -= 10 * weight
                # Draw/No Result = neutral
            
            # Normalize to 0-100
            base_score = 50
            momentum_score = base_score + momentum
            return min(max(momentum_score, 0), 100)
        except Exception as e:
            logger.error(f"Error calculating momentum: {e}")
            return 50.0
    
    def calculate_venue_advantage(self, team_name: str, venue_stats: Dict) -> float:
        """Calculate venue advantage score for a team"""
        try:
            matches_at_venue = venue_stats.get('matches_played', 0)
            wins_at_venue = venue_stats.get('wins', 0)
            
            if matches_at_venue == 0:
                return 50.0  # Neutral if no history
            
            win_rate = (wins_at_venue / matches_at_venue) * 100
            
            # Adjust for sample size
            confidence_factor = min(matches_at_venue / 10, 1.0)
            adjusted_score = (win_rate * confidence_factor) + (50 * (1 - confidence_factor))
            
            return min(max(adjusted_score, 0), 100)
        except Exception as e:
            logger.error(f"Error calculating venue advantage: {e}")
            return 50.0
    
    def calculate_matchup_advantage(self, player_stats: Dict, opponent_stats: Dict) -> Dict:
        """Calculate player vs opponent matchup advantage"""
        try:
            advantage = {
                "batting_advantage": 50.0,
                "bowling_advantage": 50.0,
                "overall_advantage": 50.0
            }
            
            # Compare batting vs bowling
            player_sr = player_stats.get('strike_rate', 100)
            opponent_economy = opponent_stats.get('economy_rate', 7.0)
            
            # Higher strike rate vs lower economy = advantage
            if opponent_economy > 0:
                batting_advantage = (player_sr / opponent_economy) * 10
                advantage["batting_advantage"] = min(max(batting_advantage, 0), 100)
            
            # Compare bowling vs batting
            player_economy = player_stats.get('economy_rate', 7.0)
            opponent_sr = opponent_stats.get('strike_rate', 100)
            
            if opponent_sr > 0:
                bowling_advantage = (100 / opponent_sr) * player_economy * 10
                advantage["bowling_advantage"] = min(max(bowling_advantage, 0), 100)
            
            advantage["overall_advantage"] = (
                advantage["batting_advantage"] + advantage["bowling_advantage"]
            ) / 2
            
            return advantage
        except Exception as e:
            logger.error(f"Error calculating matchup advantage: {e}")
            return {
                "batting_advantage": 50.0,
                "bowling_advantage": 50.0,
                "overall_advantage": 50.0
            }
    
    def predict_win_probability(
        self, 
        team1_stats: Dict, 
        team2_stats: Dict,
        context: Dict
    ) -> Dict:
        """Predict match win probability based on statistics"""
        try:
            # Factors to consider
            team1_score = 50.0
            team2_score = 50.0
            
            # Recent form (30% weight)
            team1_form = team1_stats.get('momentum_score', 50)
            team2_form = team2_stats.get('momentum_score', 50)
            team1_score += (team1_form - 50) * 0.3
            team2_score += (team2_form - 50) * 0.3
            
            # Venue advantage (25% weight)
            team1_venue = team1_stats.get('venue_advantage', 50)
            team2_venue = team2_stats.get('venue_advantage', 50)
            team1_score += (team1_venue - 50) * 0.25
            team2_score += (team2_venue - 50) * 0.25
            
            # Head-to-head (20% weight)
            h2h_advantage = context.get('h2h_advantage', 0)  # -50 to +50
            team1_score += h2h_advantage * 0.2
            team2_score -= h2h_advantage * 0.2
            
            # Team strength (25% weight)
            team1_strength = team1_stats.get('overall_strength', 50)
            team2_strength = team2_stats.get('overall_strength', 50)
            team1_score += (team1_strength - 50) * 0.25
            team2_score += (team2_strength - 50) * 0.25
            
            # Normalize to probabilities
            total = team1_score + team2_score
            team1_prob = (team1_score / total) * 100 if total > 0 else 50
            team2_prob = (team2_score / total) * 100 if total > 0 else 50
            
            # Calculate confidence based on data quality
            data_quality = min(
                team1_stats.get('data_quality', 50),
                team2_stats.get('data_quality', 50)
            )
            
            return {
                "team1_win_probability": round(team1_prob, 2),
                "team2_win_probability": round(team2_prob, 2),
                "confidence": round(data_quality, 2),
                "factors": {
                    "form": {"team1": team1_form, "team2": team2_form},
                    "venue": {"team1": team1_venue, "team2": team2_venue},
                    "strength": {"team1": team1_strength, "team2": team2_strength}
                }
            }
        except Exception as e:
            logger.error(f"Error predicting win probability: {e}")
            return {
                "team1_win_probability": 50.0,
                "team2_win_probability": 50.0,
                "confidence": 30.0,
                "factors": {}
            }
    
    def analyze_phase_performance(self, innings_data: Dict) -> Dict:
        """Analyze performance in different match phases"""
        try:
            phases = {
                "powerplay": {"overs": "1-6", "runs": 0, "wickets": 0, "run_rate": 0},
                "middle": {"overs": "7-15", "runs": 0, "wickets": 0, "run_rate": 0},
                "death": {"overs": "16-20", "runs": 0, "wickets": 0, "run_rate": 0}
            }
            
            # Parse innings data and categorize by phase
            # This is a simplified version - actual implementation would parse ball-by-ball data
            
            return phases
        except Exception as e:
            logger.error(f"Error analyzing phase performance: {e}")
            return {}

# Singleton instance
analytics_service = AnalyticsService()
