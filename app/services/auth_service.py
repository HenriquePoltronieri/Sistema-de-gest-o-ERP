# Serviço de autenticação — lógica de cadastro e login

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin
from app.utils.auth import hash_senha, verificar_senha, criar_token


def registrar_usuario(db: Session, dados: UserCreate) -> User:
    """Cadastra um novo usuário no banco de dados."""

    # Verifica se já existe um usuário com esse e-mail
    usuario_existente = db.query(User).filter(User.email == dados.email).first()
    if usuario_existente:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="E-mail já cadastrado"
        )

    # Cria o objeto usuário com a senha já criptografada
    novo_usuario = User(
        nome=dados.nome,
        email=dados.email,
        senha=hash_senha(dados.senha)
    )

    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)  # atualiza o objeto com o id gerado pelo banco
    return novo_usuario


def login_usuario(db: Session, dados: UserLogin) -> dict:
    """Verifica as credenciais e retorna um token JWT."""

    # Busca o usuário pelo e-mail
    usuario = db.query(User).filter(User.email == dados.email).first()

    # Verifica se o usuário existe e se a senha está correta
    if not usuario or not verificar_senha(dados.senha, usuario.senha):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="E-mail ou senha incorretos"
        )

    # Cria o token com o id do usuário como identificador
    token = criar_token({"sub": str(usuario.id)})
    return {"access_token": token, "token_type": "bearer"}
