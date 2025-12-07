# auth/controller.py
from fastapi import HTTPException
from auth.utils import hash_password, verify_password, create_token
from auth.models import User
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()
MONGO_URI = os.getenv("MONGO_URI")

client = AsyncIOMotorClient(MONGO_URI)
db = client["authdb"]
users = db["users"]

async def register_user(data: User):
    existing = await users.find_one({"username": data.username})
    if existing:
        raise HTTPException(status_code=400, detail="Usuario ya existe")

    hashed = hash_password(data.password)

    await users.insert_one({
        "username": data.username,
        "password": hashed
    })

    return {"message": "Usuario registrado con éxito"}

async def login_user(data: User):
    user = await users.find_one({"username": data.username})
    if not user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    if not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=400, detail="Contraseña incorrecta")

    token = create_token(data.username)

    return {"message": "Login exitoso", "token": token}
