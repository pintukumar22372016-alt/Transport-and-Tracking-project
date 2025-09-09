# models.py
from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from config import Base

def now_utc():
    return datetime.now(timezone.utc)

class Route(Base):
    __tablename__ = "routes"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String, nullable=True)
    stops = relationship("RouteStop", back_populates="route", cascade="all, delete-orphan")
    trips = relationship("Trip", back_populates="route")

class Stop(Base):
    __tablename__ = "stops"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    lat = Column(Float, nullable=False)
    lon = Column(Float, nullable=False)
    route_assoc = relationship("RouteStop", back_populates="stop")

class RouteStop(Base):
    __tablename__ = "route_stops"
    id = Column(Integer, primary_key=True)
    route_id = Column(Integer, ForeignKey("routes.id"), index=True, nullable=False)
    stop_id = Column(Integer, ForeignKey("stops.id"), index=True, nullable=False)
    sequence = Column(Integer, nullable=False)
    distance_m = Column(Float, nullable=True)

    route = relationship("Route", back_populates="stops")
    stop = relationship("Stop", back_populates="route_assoc")

    __table_args__ = (UniqueConstraint('route_id', 'sequence', name='uq_route_seq'),)

class Bus(Base):
    __tablename__ = "buses"
    id = Column(Integer, primary_key=True)
    plate = Column(String, unique=True, nullable=False)
    capacity = Column(Integer, nullable=False, default=40)
    trips = relationship("Trip", back_populates="bus")

class Trip(Base):
    __tablename__ = "trips"
    id = Column(Integer, primary_key=True)
    route_id = Column(Integer, ForeignKey("routes.id"), index=True, nullable=False)
    bus_id = Column(Integer, ForeignKey("buses.id"), index=True, nullable=False)
    start_time = Column(DateTime(timezone=True), default=now_utc, index=True)
    status = Column(String, default="ongoing")

    route = relationship("Route", back_populates="trips")
    bus = relationship("Bus", back_populates="trips")
    telemetries = relationship("Telemetry", back_populates="trip", order_by="Telemetry.timestamp",
                               cascade="all, delete-orphan")

class Telemetry(Base):
    __tablename__ = "telemetry"
    id = Column(Integer, primary_key=True)
    trip_id = Column(Integer, ForeignKey("trips.id"), index=True, nullable=False)
    timestamp = Column(DateTime(timezone=True), default=now_utc, index=True)
    lat = Column(Float, nullable=False)
    lon = Column(Float, nullable=False)
    speed_kmph = Column(Float, nullable=True)
    occupancy = Column(Integer, nullable=True)
    trip = relationship("Trip", back_populates="telemetries")

class BusSchedule(Base):
    __tablename__ = "bus_schedules"
    id = Column(Integer, primary_key=True)
    bus_id = Column(Integer, ForeignKey("buses.id"), index=True, nullable=False)
    stop_id = Column(Integer, ForeignKey("stops.id"), index=True, nullable=False)
    arrival_time = Column(String, nullable=False)
    departure_time = Column(String, nullable=True)

    __table_args__ = (UniqueConstraint("bus_id", "stop_id", name="uq_bus_stop_sched"),)
