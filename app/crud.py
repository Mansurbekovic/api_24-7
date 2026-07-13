from typing import Optional

from sqlalchemy import asc, desc
from sqlalchemy.orm import Session

from . import models, schemas


def get_car(db: Session, car_id: int) -> Optional[models.Car]:
    return db.query(models.Car).filter(models.Car.id == car_id).first()


def get_cars(
    db: Session,
    page: int = 1,
    page_size: int = 20,
    brand: Optional[str] = None,
    model_name: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    min_year: Optional[int] = None,
    max_year: Optional[int] = None,
    is_available: Optional[bool] = None,
    sort_by: str = "id",
    order: str = "desc",
):
    query = db.query(models.Car)

    if brand:
        query = query.filter(models.Car.brand.ilike(f"%{brand}%"))
    if model_name:
        query = query.filter(models.Car.model.ilike(f"%{model_name}%"))
    if min_price is not None:
        query = query.filter(models.Car.price >= min_price)
    if max_price is not None:
        query = query.filter(models.Car.price <= max_price)
    if min_year is not None:
        query = query.filter(models.Car.year >= min_year)
    if max_year is not None:
        query = query.filter(models.Car.year <= max_year)
    if is_available is not None:
        query = query.filter(models.Car.is_available == is_available)

    total = query.count()

    sort_column = getattr(models.Car, sort_by, models.Car.id)
    query = query.order_by(desc(sort_column) if order == "desc" else asc(sort_column))

    items = query.offset((page - 1) * page_size).limit(page_size).all()
    return total, items


def create_car(db: Session, car: schemas.CarCreate) -> models.Car:
    db_car = models.Car(**car.model_dump())
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car


def update_car(db: Session, car_id: int, car: schemas.CarUpdate) -> Optional[models.Car]:
    db_car = get_car(db, car_id)
    if not db_car:
        return None
    for field, value in car.model_dump(exclude_unset=True).items():
        setattr(db_car, field, value)
    db.commit()
    db.refresh(db_car)
    return db_car


def delete_car(db: Session, car_id: int) -> bool:
    db_car = get_car(db, car_id)
    if not db_car:
        return False
    db.delete(db_car)
    db.commit()
    return True
