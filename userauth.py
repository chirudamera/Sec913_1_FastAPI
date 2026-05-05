# pip install fastapi uvicorn pydantic sqlalchemy psycopg2

from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# ================= DATABASE =================
DATABASE_URL = "postgresql+psycopg2://postgres:admin123@localhost:5432/studentportal"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# ================= MODEL =================
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    fullname = Column(String(100))
    mobile = Column(String(20))
    email = Column(String(100), unique=True)
    password = Column(String(100))

# Create table
Base.metadata.create_all(bind=engine)

# ================= FASTAPI =================
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ================= REQUEST MODELS =================
class LoginRequest(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    password: str

class UserCreate(BaseModel):
    username: Optional[str] = None
    fullname: Optional[str] = None
    mobile: Optional[str] = None
    email: Optional[str] = None
    password: str
    role: int = 1
    pending_task: int = 0

# ================= ROUTES =================

@app.get("/")
def home():
    return {"message": "FastAPI server running"}

@app.get("/products")
def get_products():
    return [
        {"name": "Laptop", "price": 7000000},
        {"name": "Mobile", "price": 20000},
        {"name": "Projector", "price": 22222},
        {"name": "Tablet", "price": 30000}
    ]

@app.get("/welcome")
def welcome():
    return {"message": "Welcome to Sec913 New"}

# ================= LOGIN =================
@app.post("/login")
def login(data: LoginRequest):
    db = SessionLocal()

    email = data.email or data.username
    if not email:
        db.close()
        return {"message": "Email is required", "UserStatus": 0}
    
    user = db.query(User).filter(
        User.email == email,
        User.password == data.password
    ).first()
    
    db.close()

    if user:
        return {
            "UserStatus": 1,
            "message": "Login successful"
        }
    else:
        return {"UserStatus": 0, "message": "Invalid email or password"}

# ================= ADD USER =================
@app.post("/signup")
@app.post("/add_user")
def add_user(user: UserCreate):
    db = SessionLocal()

    email = user.email or user.username
    if not email:
        db.close()
        return {"message": "Email is required"}

    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        db.close()
        return {"message": "Email already registered"}

    new_user = User(
        fullname=user.fullname,
        mobile=user.mobile,
        email=email,
        password=user.password,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    db.close()

    return {
        "message": "Signup successful",
        "user_id": new_user.id
    }
