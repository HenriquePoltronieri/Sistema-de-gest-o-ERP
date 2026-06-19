# Schemas do usuário — validam os dados que entram e saem da API

from pydantic import BaseModel, EmailStr


# Dados necessários para criar um novo usuário
class UserCreate(BaseModel):
    nome: str
    email: EmailStr
    senha: str


# Dados retornados pela API (sem a senha por segurança)
class UserResponse(BaseModel):
    id: int
    nome: str
    email: str

    class Config:
        from_attributes = True  # permite converter objetos SQLAlchemy para Pydantic


# Dados de login
class UserLogin(BaseModel):
    email: EmailStr
    senha: str


# Token JWT retornado após login bem-sucedido
class Token(BaseModel):
    access_token: str
    token_type: str
