from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text
from sqlalchemy.sql import func

from .database import Base


class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    brand = Column(String(100), nullable=False, index=True)       # Masalan: Chevrolet
    model = Column(String(100), nullable=False, index=True)       # Masalan: Cobalt
    year = Column(Integer, nullable=False, index=True)            # Ishlab chiqarilgan yili
    color = Column(String(50), nullable=True)
    price = Column(Float, nullable=False, index=True)             # Narxi (USD yoki UZS)
    mileage = Column(Integer, nullable=True)                      # Probeg (km)
    fuel_type = Column(String(50), nullable=True)                 # Benzin/Dizel/Gaz/Elektr
    transmission = Column(String(50), nullable=True)               # Mexanika/Avtomat
    description = Column(Text, nullable=True)
    image_url = Column(String(500), nullable=True)
    is_available = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
