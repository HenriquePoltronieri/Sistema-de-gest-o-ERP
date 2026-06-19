from sqlalchemy.orm import Session
from backend.models.sale import Sale, SaleItem
from backend.models.product import Product
from backend.utils.errors import AppError


def criar_venda(db: Session, dados: dict) -> Sale:
    valor_total = 0.0
    itens_para_salvar = []

    for item in dados["itens"]:
        produto = db.query(Product).filter(Product.id == item["product_id"]).first()
        if not produto:
            raise AppError(404, f"Produto com id {item['product_id']} não encontrado")
        if produto.quantidade_estoque < item["quantidade"]:
            raise AppError(
                400,
                f"Estoque insuficiente para '{produto.nome}'. "
                f"Disponível: {produto.quantidade_estoque}, solicitado: {item['quantidade']}"
            )
        valor_total += produto.preco * item["quantidade"]
        itens_para_salvar.append({
            "produto": produto,
            "quantidade": item["quantidade"],
            "preco_unitario": produto.preco
        })

    nova_venda = Sale(customer_id=dados.get("customer_id"), valor_total=valor_total)
    db.add(nova_venda)
    db.flush()

    for item_data in itens_para_salvar:
        db.add(SaleItem(
            sale_id=nova_venda.id,
            product_id=item_data["produto"].id,
            quantidade=item_data["quantidade"],
            preco_unitario=item_data["preco_unitario"]
        ))
        item_data["produto"].quantidade_estoque -= item_data["quantidade"]

    db.commit()
    db.refresh(nova_venda)
    return nova_venda


def listar_vendas(db: Session) -> list:
    return db.query(Sale).all()


def buscar_venda(db: Session, venda_id: int) -> Sale:
    venda = db.query(Sale).filter(Sale.id == venda_id).first()
    if not venda:
        raise AppError(404, "Venda não encontrada")
    return venda
