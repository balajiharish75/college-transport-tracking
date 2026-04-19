from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from geoalchemy2 import Geometry

Base = declarative_base()

class VehicleTelemetry(Base):
    __tablename__ = 'vehicle_telemetry'
    
    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(String, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    speed = Column(Float)  # km/h
    heading = Column(Float)  # degrees
    route_id = Column(String, nullable=True)
    destination = Column(String, nullable=True)
    occupancy = Column(Integer, nullable=True)
    geom = Column(Geometry('POINT', srid=4326))