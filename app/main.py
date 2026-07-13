from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session

from . import crud, models, schemas
from .auth import verify_api_key
from .database import Base, SessionLocal, engine, get_db

# Jadvallarni avtomatik yaratish (birinchi ishga tushganda)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Mashina API",
    description="Avtomobillarni qo'shish, ko'rish, tahrirlash va o'chirish uchun REST API. "
    "PostgreSQL + FastAPI asosida qurilgan.",
    version="1.0.0",
)

# Frontend (boshqa domendan) so'rov yubora olishi uchun CORS ochiq qilib qo'yildi.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "message": "Mashina API ishlayapti 🚗"}


@app.get("/health", tags=["Health"])
def health_check(db: Session = Depends(get_db)):
    """Render/UptimeRobot kabi xizmatlar uchun soddaligicha sog'lik tekshiruvi.
    Bu endpointni har 5-10 daqiqada ping qilib turish server uxlab qolishining
    (free tierda) oldini oladi va bazaga ulanish ham tekshiriladi."""
    try:
        db.execute(text("SELECT 1"))
        db_status = "connected"
    except Exception as e:  # noqa: BLE001
        db_status = f"error: {e}"
    return {"status": "healthy", "database": db_status}


@app.post("/cars", response_model=schemas.CarOut, status_code=201, tags=["Cars"])
def create_car(
    car: schemas.CarCreate,
    db: Session = Depends(get_db),
    _auth: bool = Depends(verify_api_key),
):
    return crud.create_car(db, car)


@app.get("/cars", response_model=schemas.CarListResponse, tags=["Cars"])
def list_cars(
    db: Session = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    brand: Optional[str] = Query(None, description="Marka bo'yicha qidirish"),
    model_name: Optional[str] = Query(None, alias="model", description="Model bo'yicha qidirish"),
    min_price: Optional[float] = Query(None),
    max_price: Optional[float] = Query(None),
    min_year: Optional[int] = Query(None),
    max_year: Optional[int] = Query(None),
    is_available: Optional[bool] = Query(None),
    sort_by: str = Query("id", description="id, price, year, brand, created_at"),
    order: str = Query("desc", pattern="^(asc|desc)$"),
):
    total, items = crud.get_cars(
        db,
        page=page,
        page_size=page_size,
        brand=brand,
        model_name=model_name,
        min_price=min_price,
        max_price=max_price,
        min_year=min_year,
        max_year=max_year,
        is_available=is_available,
        sort_by=sort_by,
        order=order,
    )
    return schemas.CarListResponse(total=total, page=page, page_size=page_size, items=items)


@app.get("/cars/{car_id}", response_model=schemas.CarOut, tags=["Cars"])
def get_car(car_id: int, db: Session = Depends(get_db)):
    db_car = crud.get_car(db, car_id)
    if not db_car:
        raise HTTPException(status_code=404, detail="Mashina topilmadi")
    return db_car


@app.put("/cars/{car_id}", response_model=schemas.CarOut, tags=["Cars"])
def update_car(
    car_id: int,
    car: schemas.CarUpdate,
    db: Session = Depends(get_db),
    _auth: bool = Depends(verify_api_key),
):
    db_car = crud.update_car(db, car_id, car)
    if not db_car:
        raise HTTPException(status_code=404, detail="Mashina topilmadi")
    return db_car


@app.delete("/cars/{car_id}", status_code=204, tags=["Cars"])
def delete_car(
    car_id: int,
    db: Session = Depends(get_db),
    _auth: bool = Depends(verify_api_key),
):
    deleted = crud.delete_car(db, car_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Mashina topilmadi")
    return None
