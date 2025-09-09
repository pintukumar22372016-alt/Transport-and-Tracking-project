# schemas.py
from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import datetime

class StopOut(BaseModel):
    id: int
    name: str
    lat: float
    lon: float
    class Config: orm_mode = True

class RouteStopOut(BaseModel):
    stop: StopOut
    sequence: int
    distance_m: Optional[float] = None
    class Config: orm_mode = True

class RouteOut(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    stops: List[RouteStopOut]
    class Config: orm_mode = True

class CreateRouteIn(BaseModel):
    name: str
    description: Optional[str] = None

class CreateStopIn(BaseModel):
    name: str
    lat: float
    lon: float

class AddStopToRouteIn(BaseModel):
    stop_id: int
    sequence: int = Field(ge=1)
    distance_m: Optional[float] = None

class CreateBusIn(BaseModel):
    plate: str
    capacity: int = Field(default=40, ge=1)

class TripCreateIn(BaseModel):
    route_id: int
    bus_id: int

class TelemetryIn(BaseModel):
    trip_id: int
    lat: float
    lon: float
    speed_kmph: Optional[float] = None
    occupancy: Optional[int] = Field(None, ge=0)
    timestamp: Optional[datetime] = None
    @validator("timestamp", pre=True)
    def parse_ts(cls, v):
        if v is None: return None
        if isinstance(v, str): return datetime.fromisoformat(v)
        return v
