
# database.py
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# ---- PostgreSQL Database URL ----
# Replace username, password, host, port, and database name
DATABASE_URL = "postgresql+psycopg2://postgres:deva@localhost:5433/to_do_db"

# ---- SQLAlchemy Engine ----
engine = create_engine(DATABASE_URL)

# ---- Session ----
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ---- Base ----
Base = declarative_base()

# ---- Table Model ----
class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price = Column(Float)
    description = Column(String)

# ✅ New User model
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    
 
