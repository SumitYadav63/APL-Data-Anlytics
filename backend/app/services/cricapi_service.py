import httpx
from typing import Optional, List, Dict
from app.core.config import settings
from loguru import logger

class CricAPIService:
    """Service for interacting with CricAPI"""
    
    def __init__(self):
        self.base_url = settings.CRICAPI_BASE_URL
        self.api_key = settings.CRICAPI_KEY
        self.client = httpx.AsyncClient(timeout=30.0)
    
    async def _make_request(self, endpoint: str, params: Optional[Dict] = None) -> Dict:
        """Make HTTP request to CricAPI"""
        try:
            url = f"{self.base_url}/{endpoint}"
            request_params = {"apikey": self.api_key}
            if params:
                request_params.update(params)
            
            response = await self.client.get(url, params=request_params)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            logger.error(f"CricAPI request failed: {e}")
            raise Exception(f"Failed to fetch data from CricAPI: {str(e)}")
    
    async def get_current_matches(self, offset: int = 0) -> Dict:
        """Get list of current matches"""
        return await self._make_request("currentMatches", {"offset": offset})
    
    async def get_matches(self, offset: int = 0) -> Dict:
        """Get list of all matches"""
        return await self._make_request("matches", {"offset": offset})
    
    async def get_match_info(self, match_id: str) -> Dict:
        """Get detailed match information"""
        return await self._make_request("match_info", {"id": match_id})
    
    async def get_match_scorecard(self, match_id: str) -> Dict:
        """Get match scorecard"""
        return await self._make_request("match_scorecard", {"id": match_id})
    
    async def get_match_squad(self, match_id: str) -> Dict:
        """Get match squad"""
        return await self._make_request("match_squad", {"id": match_id})
    
    async def get_players(self, offset: int = 0, search: Optional[str] = None) -> Dict:
        """Get list of players"""
        params = {"offset": offset}
        if search:
            params["search"] = search
        return await self._make_request("players", params)
    
    async def get_player_info(self, player_id: str) -> Dict:
        """Get detailed player information"""
        return await self._make_request("players_info", {"id": player_id})
    
    async def get_series_info(self, series_id: str) -> Dict:
        """Get series information"""
        return await self._make_request("series_info", {"id": series_id})
    
    async def get_countries(self) -> Dict:
        """Get list of countries"""
        return await self._make_request("countries")
    
    async def close(self):
        """Close HTTP client"""
        await self.client.aclose()

# Singleton instance
cricapi_service = CricAPIService()
