# Model do produto — representa a tabela "products" no banco de dados

from sqlalchemy import Column, Integer, String, Float, Text
from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(150), nullable=False)
    descricao = Column(Text, nullable=True)
    preco = Column(Float, nullable=False)
    quantidade_estoque = Column(Integer, default=0)
    categoria = Column(String(100), nullable=True)
