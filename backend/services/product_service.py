from sqlalchemy.orm import Session
from backend.models.product import Product
from backend.utils.errors import AppError


def criar_produto(db: Session, dados: dict) -> Product:
    novo = Product(
        nome=dados["nome"],
        descricao=dados.get("descricao"),
        preco=dados["preco"],
        quantidade_estoque=dados.get("quantidade_estoque", 0),
        categoria=dados.get("categoria")
    )
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


def listar_produtos(db: Session) -> list:
    return db.query(Product).all()


def buscar_produto(db: Session, produto_id: int) -> Product:
    produto = db.query(Product).filter(Product.id == produto_id).first()
    if not produto:
        raise AppError(404, "Produto não encontrado")
    return produto


def atualizar_produto(db: Session, produto_id: int, dados: dict) -> Product:
    produto = buscar_produto(db, produto_id)
    for campo, valor in dados.items():
        setattr(produto, campo, valor)
    db.commit()
    db.refresh(produto)
    return produto


def deletar_produto(db: Session, produto_id: int) -> dict:
    produto = buscar_produto(db, produto_id)
    db.delete(produto)
    db.commit()
    return {"mensagem": "Produto deletado com sucesso"}
