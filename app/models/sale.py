# Models de venda — representam as tabelas "sales" e "sale_items" no banco

from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=True)
    valor_total = Column(Float, nullable=False, default=0.0)
    data_venda = Column(DateTime, default=func.now())  # data preenchida automaticamente

    # Relacionamento com os itens da venda
    itens = relationship("SaleItem", back_populates="venda")
    cliente = relationship("Customer")


class SaleItem(Base):
    __tablename__ = "sale_items"

    id = Column(Integer, primary_key=True, index=True)
    sale_id = Column(Integer, ForeignKey("sales.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantidade = Column(Integer, nullable=False)
    preco_unitario = Column(Float, nullable=False)

    # Relacionamentos para acessar os dados da venda e do produto
    venda = relationship("Sale", back_populates="itens")
    produto = relationship("Product")
