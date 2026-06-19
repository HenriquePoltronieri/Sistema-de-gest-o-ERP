# Serviço de vendas — lógica de criação e consulta de vendas

from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.sale import Sale, SaleItem
from app.models.product import Product
from app.schemas.sale import SaleCreate


def criar_venda(db: Session, dados: SaleCreate) -> Sale:
    """
    Registra uma nova venda.
    - Verifica estoque de cada produto antes de confirmar
    - Desconta o estoque automaticamente
    - Calcula o valor total da venda
    """

    valor_total = 0.0
    itens_para_salvar = []

    # Primeiro, valida todos os itens antes de salvar qualquer coisa
    for item in dados.itens:
        produto = db.query(Product).filter(Product.id == item.product_id).first()

        if not produto:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Produto com id {item.product_id} não encontrado"
            )

        if produto.quantidade_estoque < item.quantidade:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Estoque insuficiente para o produto '{produto.nome}'. "
                       f"Disponível: {produto.quantidade_estoque}, solicitado: {item.quantidade}"
            )

        # Calcula o subtotal do item
        subtotal = produto.preco * item.quantidade
        valor_total += subtotal

        itens_para_salvar.append({
            "produto": produto,
            "quantidade": item.quantidade,
            "preco_unitario": produto.preco
        })

    # Tudo certo — cria a venda
    nova_venda = Sale(
        customer_id=dados.customer_id,
        valor_total=valor_total
    )
    db.add(nova_venda)
    db.flush()  # garante que o id da venda seja gerado antes de criar os itens

    # Cria os itens e desconta o estoque
    for item_data in itens_para_salvar:
        item_venda = SaleItem(
            sale_id=nova_venda.id,
            product_id=item_data["produto"].id,
            quantidade=item_data["quantidade"],
            preco_unitario=item_data["preco_unitario"]
        )
        db.add(item_venda)

        # Desconta do estoque
        item_data["produto"].quantidade_estoque -= item_data["quantidade"]

    db.commit()
    db.refresh(nova_venda)
    return nova_venda


def listar_vendas(db: Session) -> list[Sale]:
    """Retorna todas as vendas com seus itens."""
    return db.query(Sale).all()


def buscar_venda(db: Session, venda_id: int) -> Sale:
    """Retorna uma venda pelo ID ou lança erro 404 se não encontrar."""
    venda = db.query(Sale).filter(Sale.id == venda_id).first()
    if not venda:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Venda não encontrada")
    return venda
