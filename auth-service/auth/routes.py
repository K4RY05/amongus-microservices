# routes.py
from fastapi import APIRouter, HTTPException
from .models import UserRegister, UserLogin, User
from .security import hash_password, verify_password, create_access_token
from .database import fake_users_db

router = APIRouter()

@router.post("/register")
def register(user: UserRegister):
    if user.username in fake_users_db:
        raise HTTPException(status_code=400, detail="El usuario ya existe")

    fake_users_db[user.username] = {
        "username": user.username,
        "password": hash_password(user.password)
    }

    return {"message": "Usuario registrado correctamente"}

@router.post("/login")
def login(user: UserLogin):
    db_user = fake_users_db.get(user.username)

    if not db_user:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Contraseña incorrecta")

    token = create_access_token(user.username)

    return {
        "message": "Login correcto",
        "access_token": token,
        "token_type": "bearer"
    }


@router.get("/verify-token")
def verify_token(token: str):
    return {"valid": True}
