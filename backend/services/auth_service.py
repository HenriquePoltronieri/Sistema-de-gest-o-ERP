from sqlalchemy.orm import Session
from backend.models.user import User
from backend.utils.auth import hash_senha, verificar_senha, criar_token
from backend.utils.errors import AppError


def registrar_usuario(db: Session, dados: dict) -> User:
    usuario_existente = db.query(User).filter(User.email == dados["email"]).first()
    if usuario_existente:
        raise AppError(400, "E-mail já cadastrado")

    novo_usuario = User(
        nome=dados["nome"],
        email=dados["email"],
        senha=hash_senha(dados["senha"])
    )
    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)
    return novo_usuario


def login_usuario(db: Session, dados: dict) -> dict:
    usuario = db.query(User).filter(User.email == dados["email"]).first()
    if not usuario or not verificar_senha(dados["senha"], usuario.senha):
        raise AppError(401, "E-mail ou senha incorretos")

    token = criar_token({"sub": str(usuario.id)})
    return {"access_token": token, "token_type": "bearer"}
