from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class CarBase(BaseModel):
    brand: str = Field(..., min_length=1, max_length=100, examples=["Chevrolet"])
    model: str = Field(..., min_length=1, max_length=100, examples=["Cobalt"])
    year: int = Field(..., ge=1950, le=2100, examples=[2022])
    color: Optional[str] = Field(None, max_length=50, examples=["Oq"])
    price: float = Field(..., gt=0, examples=[13500])
    mileage: Optional[int] = Field(None, ge=0, examples=[35000])
    fuel_type: Optional[str] = Field(None, max_length=50, examples=["Benzin"])
    transmission: Optional[str] = Field(None, max_length=50, examples=["Avtomat"])
    description: Optional[str] = Field(None, examples=["A'lo holatda, birinchi egasi"])
    image_url: Optional[str] = Field(None, examples=["https://example.com/car.jpg"])
    is_available: Optional[bool] = True


class CarCreate(CarBase):
    pass


class CarUpdate(BaseModel):
    brand: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    color: Optional[str] = None
    price: Optional[float] = None
    mileage: Optional[int] = None
    fuel_type: Optional[str] = None
    transmission: Optional[str] = None
    description: Optional[str] = None
    image_url: Optional[str] = None
    is_available: Optional[bool] = None


class CarOut(CarBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None


class CarListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: list[CarOut]
