from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from app.services.cricbuzz_service import cricbuzz_service
from loguru import logger

router = APIRouter()

@router.get("/live")
async def get_live_matches():
    """Get all live matches"""
    try:
        result = await cricbuzz_service.get_live_matches()
        return result
    except Exception as e:
        logger.error(f"Error fetching live matches: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/upcoming")
async def get_upcoming_matches():
    """Get upcoming matches"""
    try:
        result = await cricbuzz_service.get_upcoming_matches()
        return result
    except Exception as e:
        logger.error(f"Error fetching upcoming matches: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recent")
async def get_recent_matches():
    """Get recent matches"""
    try:
        result = await cricbuzz_service.get_recent_matches()
        return result
    except Exception as e:
        logger.error(f"Error fetching recent matches: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{match_id}/scorecard")
async def get_match_scorecard(match_id: str):
    """Get scorecard for a specific match"""
    try:
        result = await cricbuzz_service.get_match_scorecard(match_id)
        return result
    except Exception as e:
        logger.error(f"Error fetching match scorecard: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{match_id}/commentary")
async def get_match_commentary(match_id: str):
    """Get commentary for a specific match"""
    try:
        result = await cricbuzz_service.get_match_commentary(match_id)
        return result
    except Exception as e:
        logger.error(f"Error fetching match commentary: {e}")
        raise HTTPException(status_code=500, detail=str(e))
