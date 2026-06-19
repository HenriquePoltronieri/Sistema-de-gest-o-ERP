# Funções utilitárias para autenticação: JWT e criptografia de senha

import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
TOKEN_EXPIRA_EM_MINUTOS = 60 * 24  # 24 horas

# Configuração do passlib para usar bcrypt na criptografia de senhas
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Esquema de autenticação via Bearer token
bearer_scheme = HTTPBearer()


def hash_senha(senha: str) -> str:
    """Criptografa a senha antes de salvar no banco."""
    return pwd_context.hash(senha)


def verificar_senha(senha_texto: str, senha_hash: str) -> bool:
    """Compara a senha digitada com o hash salvo no banco."""
    return pwd_context.verify(senha_texto, senha_hash)


def criar_token(dados: dict) -> str:
    """Cria um token JWT com os dados do usuário e prazo de validade."""
    payload = dados.copy()
    expiracao = datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRA_EM_MINUTOS)
    payload.update({"exp": expiracao})
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token


def obter_usuario_atual(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db)
) -> User:
    """
    Dependência usada nas rotas protegidas.
    Lê o token do header Authorization e retorna o usuário logado.
    """
    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token inválido")
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token inválido ou expirado")

    usuario = db.query(User).filter(User.id == int(user_id)).first()
    if usuario is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuário não encontrado")

    return usuario
