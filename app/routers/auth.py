# Router de autenticação — endpoints de cadastro e login

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import UserCreate, UserLogin, UserResponse, Token
from app.services import auth_service

router = APIRouter(prefix="/auth", tags=["Autenticação"])


@router.post("/register", response_model=UserResponse, status_code=201)
def register(dados: UserCreate, db: Session = Depends(get_db)):
    """Cadastra um novo usuário no sistema."""
    return auth_service.registrar_usuario(db, dados)


@router.post("/login", response_model=Token)
def login(dados: UserLogin, db: Session = Depends(get_db)):
    """Autentica o usuário e retorna um token JWT."""
    return auth_service.login_usuario(db, dados)
