from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models import Route, Stop, RouteStop, Bus, Trip
from schemas import (
    RouteOut, CreateRouteIn, CreateStopIn, AddStopToRouteIn,
    StopOut, CreateBusIn, TripCreateIn, RouteStopOut
)

router = APIRouter()

# ----------------- ROUTES -----------------
@router.post("/routes", response_model=RouteOut)
def create_route(payload: CreateRouteIn, db: Session = Depends(get_db)):
    r = Route(name=payload.name, description=payload.description)
    db.add(r); db.commit(); db.refresh(r)
    return RouteOut(id=r.id, name=r.name, description=r.description, stops=[])

@router.get("/routes", response_model=List[RouteOut])
def list_routes(db: Session = Depends(get_db)):
    rs = db.query(Route).all(); out = []
    for r in rs:
        assoc = db.query(RouteStop).filter(RouteStop.route_id == r.id).order_by(RouteStop.sequence).all()
        out.append(RouteOut(
            id=r.id,
            name=r.name,
            description=r.description,
            stops=[
                RouteStopOut(stop=StopOut.from_orm(a.stop),
                             sequence=a.sequence,
                             distance_m=a.distance_m)
                for a in assoc
            ]
        ))
    return out

# ----------------- STOPS -----------------
@router.post("/stops", response_model=StopOut)
def create_stop(payload: CreateStopIn, db: Session = Depends(get_db)):
    s = Stop(**payload.dict())
    db.add(s); db.commit(); db.refresh(s)
    return StopOut.from_orm(s)

# Predefined stops (Bareilly, Satelite, Pilibhit, Shahjahanpur, Nektia, Bareilly Junction)
@router.post("/stops/seed")
def seed_stops(db: Session = Depends(get_db)):
    if db.query(Stop).count() > 0:
        return {"detail": "Stops already exist"}

    stops = [
        Stop(name="Bareilly", lat=28.3670, lon=79.4304),
        Stop(name="Satelite", lat=28.3800, lon=79.4500),
        Stop(name="Pilibhit", lat=28.6300, lon=79.8000),
        Stop(name="Shahjahanpur", lat=27.8800, lon=79.9100),
        Stop(name="Nektia", lat=28.4700, lon=79.5100),
        Stop(name="Bareilly Junction", lat=28.3675, lon=79.4319),
    ]
    db.add_all(stops); db.commit()
    return {"detail": "Stops seeded successfully"}

# ----------------- ROUTE → STOP mapping -----------------
@router.post("/routes/{route_id}/stops")
def add_stop_to_route(route_id: int = Path(..., ge=1), payload: AddStopToRouteIn = None, db: Session = Depends(get_db)):
    if not db.get(Route, route_id):
        raise HTTPException(404, "Route not found")
    if not db.get(Stop, payload.stop_id):
        raise HTTPException(404, "Stop not found")
    assoc = RouteStop(route_id=route_id, stop_id=payload.stop_id,
                      sequence=payload.sequence, distance_m=payload.distance_m)
    db.add(assoc); db.commit()
    return {"detail": "Stop added to route"}

# ----------------- BUSES -----------------
@router.post("/buses")
def create_bus(payload: CreateBusIn, db: Session = Depends(get_db)):
    b = Bus(**payload.dict())
    db.add(b); db.commit(); db.refresh(b)
    return {"id": b.id, "plate": b.plate, "capacity": b.capacity}

# ----------------- TRIPS -----------------
@router.post("/trips")
def create_trip(payload: TripCreateIn, db: Session = Depends(get_db)):
    if not db.get(Route, payload.route_id) or not db.get(Bus, payload.bus_id):
        raise HTTPException(404, "Route or Bus not found")
    t = Trip(route_id=payload.route_id, bus_id=payload.bus_id, status="ongoing")
    db.add(t); db.commit(); db.refresh(t)
    return {"trip_id": t.id}
