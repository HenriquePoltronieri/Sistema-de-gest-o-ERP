# Schemas do cliente — validam os dados que entram e saem da API

from pydantic import BaseModel
from typing import Optional


# Dados para criar um novo cliente
class CustomerCreate(BaseModel):
    nome: str
    telefone: Optional[str] = None
    email: Optional[str] = None


# Dados para atualizar um cliente (todos opcionais)
class CustomerUpdate(BaseModel):
    nome: Optional[str] = None
    telefone: Optional[str] = None
    email: Optional[str] = None


# Dados retornados pela API
class CustomerResponse(BaseModel):
    id: int
    nome: str
    telefone: Optional[str]
    email: Optional[str]

    class Config:
        from_attributes = True
