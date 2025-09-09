# utils.py
import math
from datetime import datetime, timezone
from sqlalchemy.orm import Session
from models import Telemetry

def now_utc() -> datetime:
    return datetime.now(timezone.utc)

def haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371000.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def get_latest_telemetry(db: Session, trip_id: int) -> Telemetry | None:
    return db.query(Telemetry).filter(Telemetry.trip_id == trip_id).order_by(Telemetry.timestamp.desc()).first()

def estimate_eta_seconds(distance_m: float, speed_kmph: float | None) -> int:
    speed_mps = (speed_kmph * 1000.0 / 3600.0) if (speed_kmph and speed_kmph > 1) else 6.0
    if speed_mps <= 0: speed_mps = 6.0
    return int(max(5, distance_m / speed_mps))
