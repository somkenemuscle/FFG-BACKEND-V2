from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
from passlib.context import CryptContext
import jwt
import os
from datetime import datetime, timedelta

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

router = APIRouter()

# MongoDB connection
client = AsyncIOMotorClient(os.getenv("MONGO_URI"))
db = client["mydatabase"]
users_collection = db["users"]

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT Secret
SECRET_KEY = os.getenv("JWT_SECRET")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours


# ------------ MODELS ----------------
class UserBase(BaseModel):
    fullname: str
    lastname: str
    email: EmailStr
    phoneNumber: str
    role: str


class UserCreate(UserBase):
    password: str


class UserOut(UserBase):
    id: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# ------------ HELPERS ----------------
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


async def get_user_by_email(email: str):
    return await users_collection.find_one({"email": email})


async def get_user_by_phone(phone: str):
    return await users_collection.find_one({"phoneNumber": phone})


# ------------ ROUTES ----------------
@router.post("/signup")
async def sign_up_user(user: UserCreate):
    # Check if user already exists
    existing_user = await users_collection.find_one({
        "$or": [{"email": user.email}, {"phoneNumber": user.phoneNumber}]
    })

    if existing_user:
        raise HTTPException(status_code=409, detail="User already exists")

    # Hash password
    hashed_password = pwd_context.hash(user.password)

    # Create user
    new_user = {
        "fullname": user.fullname,
        "lastname": user.lastname,
        "email": user.email,
        "password": hashed_password,
        "phoneNumber": user.phoneNumber,
        "role": user.role,
    }

    result = await users_collection.insert_one(new_user)
    new_user["_id"] = str(result.inserted_id)

    # Generate token
    token = create_access_token({"sub": new_user["_id"], "email": new_user["email"]})

    return {"message": "User registered successfully", "token": token, "user": new_user}


@router.post("/signin")
async def sign_in_user(login_data: UserLogin):
    user = await get_user_by_email(login_data.email)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not pwd_context.verify(login_data.password, user["password"]):
        raise HTTPException(status_code=400, detail="Invalid email or password")

    token = create_access_token({"sub": str(user["_id"]), "email": user["email"]})

    return {"message": "Sign In successful", "token": token, "user": {**user, "_id": str(user["_id"])}}


@router.post("/signin-admin")
async def sign_in_admin(login_data: UserLogin):
    user = await get_user_by_email(login_data.email)

    if not user:
        raise HTTPException(status_code=404, detail="Admin not found")

    if not pwd_context.verify(login_data.password, user["password"]):
        raise HTTPException(status_code=400, detail="Invalid email or password")

    if user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Not authorized as admin")

    token = create_access_token({"sub": str(user["_id"]), "email": user["email"], "role": "admin"})

    return {"message": "Admin Sign In successful", "token": token, "user": {**user, "_id": str(user["_id"])}} 
