from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class Team(BaseModel):
    name: str
    short_name: Optional[str] = None
    img: Optional[str] = None

class MatchBase(BaseModel):
    id: str
    name: str
    match_type: str = Field(alias="matchType")
    status: str
    venue: str
    date: str
    date_time_gmt: str = Field(alias="dateTimeGMT")
    
    class Config:
        populate_by_name = True

class MatchDetail(MatchBase):
    teams: List[str]
    score: Optional[List[dict]] = None
    series_id: Optional[str] = Field(None, alias="seriesId")
    fantasy_enabled: Optional[bool] = Field(None, alias="fantasyEnabled")
    bbb_enabled: Optional[bool] = Field(None, alias="bbbEnabled")
    
class MatchScore(BaseModel):
    id: str
    name: str
    match_type: str = Field(alias="matchType")
    status: str
    venue: str
    date: str
    date_time_gmt: str = Field(alias="dateTimeGMT")
    teams: List[str]
    score: Optional[List[dict]] = None
    series_id: str = Field(alias="seriesId")
    fantasy_enabled: bool = Field(alias="fantasyEnabled")
    bbb_enabled: bool = Field(alias="bbbEnabled")
    has_squad: bool = Field(alias="hasSquad")
    match_started: bool = Field(alias="matchStarted")
    match_ended: bool = Field(alias="matchEnded")
    
    class Config:
        populate_by_name = True

class MatchListResponse(BaseModel):
    data: List[MatchBase]
    status: str
    info: Optional[dict] = None
