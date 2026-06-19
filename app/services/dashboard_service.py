# Serviço do dashboard — consultas de resumo e relatórios

from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.sale import Sale, SaleItem
from app.models.product import Product


def obter_faturamento(db: Session) -> dict:
    """
    Retorna o faturamento total e o número de vendas realizadas.
    Soma todos os valores_total da tabela de vendas.
    """
    resultado = db.query(
        func.sum(Sale.valor_total).label("total"),
        func.count(Sale.id).label("numero_de_vendas")
    ).first()

    return {
        "faturamento_total": resultado.total or 0.0,
        "numero_de_vendas": resultado.numero_de_vendas or 0
    }


def obter_estoque_baixo(db: Session, limite: int = 5) -> list[Product]:
    """
    Retorna os produtos com estoque abaixo do limite informado.
    Por padrão, alerta para produtos com 5 ou menos unidades.
    """
    produtos = db.query(Product).filter(Product.quantidade_estoque <= limite).all()
    return produtos


def obter_produtos_mais_vendidos(db: Session, quantidade: int = 5) -> list[dict]:
    """
    Retorna os produtos mais vendidos, ordenados pela quantidade total vendida.
    Faz um JOIN entre sale_items e products para montar o resultado.
    """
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

    # Converte os resultados para uma lista de dicionários
    return [
        {"id": r.id, "nome": r.nome, "total_vendido": r.total_vendido}
        for r in resultados
    ]
