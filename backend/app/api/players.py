from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.services.cricbuzz_service import cricbuzz_service
from loguru import logger

router = APIRouter()

@router.get("/search")
async def search_players(player_name: str = Query(..., alias="name")):
    """Search for players by name"""
    try:
        result = await cricbuzz_service.search_player(player_name)
        return result
    except Exception as e:
        logger.error(f"Error searching players: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{player_id}")
async def get_player_info(player_id: str):
    """Get detailed information about a specific player"""
    try:
        result = await cricbuzz_service.get_player_info(player_id)
        return result
    except Exception as e:
        logger.error(f"Error fetching player info: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{player_id}/career")
async def get_player_career_stats(player_id: str):
    """Get player career statistics"""
    try:
        result = await cricbuzz_service.get_player_career_stats(player_id)
        return result
    except Exception as e:
        logger.error(f"Error fetching player career stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{player_id}/batting")
async def get_player_batting_stats(player_id: str):
    """Get player batting statistics"""
    try:
        result = await cricbuzz_service.get_player_batting_stats(player_id)
        return result
    except Exception as e:
        logger.error(f"Error fetching player batting stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{player_id}/bowling")
async def get_player_bowling_stats(player_id: str):
    """Get player bowling statistics"""
    try:
        result = await cricbuzz_service.get_player_bowling_stats(player_id)
        return result
    except Exception as e:
        logger.error(f"Error fetching player bowling stats: {e}")
        raise HTTPException(status_code=500, detail=str(e))
