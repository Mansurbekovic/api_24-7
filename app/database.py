import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Render PostgreSQL odatda DATABASE_URL ni "postgres://" bilan beradi,
# lekin SQLAlchemy "postgresql://" talab qiladi -> avtomatik tuzatamiz.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./mashina.db")
if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    pool_pre_ping=True,   # 24/7 ishlash uchun muhim: "o'lik" connectionlarni avtomatik yangilaydi
    pool_recycle=280,     # Render/Postgres tomonidan uzilib qolgan connectionlarning oldini oladi
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
