from sqlalchemy.orm import Session
from sqlalchemy import func
from backend.models.sale import Sale, SaleItem
from backend.models.product import Product


def obter_faturamento(db: Session) -> dict:
    resultado = db.query(
        func.sum(Sale.valor_total).label("total"),
        func.count(Sale.id).label("numero_de_vendas")
    ).first()
    return {
        "faturamento_total": resultado.total or 0.0,
        "numero_de_vendas": resultado.numero_de_vendas or 0
    }


def obter_estoque_baixo(db: Session, limite: int = 5) -> list:
    produtos = db.query(Product).filter(Product.quantidade_estoque <= limite).all()
    return [{"id": p.id, "nome": p.nome, "quantidade_estoque": p.quantidade_estoque} for p in produtos]


def obter_produtos_mais_vendidos(db: Session, quantidade: int = 5) -> list:
    resultados = (
        db.query(
            Product.id,
            Product.nome,
            func.sum(SaleItem.quantidade).label("total_vendido")
        )
        .join(SaleItem, SaleItem.product_id == Product.id)
        .group_by(Product.id, Product.nome)
        .order_by(func.sum(SaleItem.quantidade).desc())
        .limit(quantidade)
        .all()
    )
    return [{"id": r.id, "nome": r.nome, "total_vendido": r.total_vendido} for r in resultados]
