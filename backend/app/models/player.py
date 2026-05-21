from pydantic import BaseModel, Field
from typing import Optional, List

class PlayerBase(BaseModel):
    id: str
    name: str
    country: str

class PlayerDetail(PlayerBase):
    date_of_birth: Optional[str] = Field(None, alias="dateOfBirth")
    batting_style: Optional[str] = Field(None, alias="battingStyle")
    bowling_style: Optional[str] = Field(None, alias="bowlingStyle")
    place_of_birth: Optional[str] = Field(None, alias="placeOfBirth")
    player_img: Optional[str] = Field(None, alias="playerImg")
    role: Optional[str] = None
    
    class Config:
        populate_by_name = True

class PlayerStats(BaseModel):
    player_id: str
    name: str
    recent_form: Optional[dict] = None
    batting_avg: Optional[float] = None
    bowling_avg: Optional[float] = None
    strike_rate: Optional[float] = None
    economy_rate: Optional[float] = None

class PlayerListResponse(BaseModel):
    data: List[PlayerBase]
    status: str
    info: Optional[dict] = None
