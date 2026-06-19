from flask import Blueprint, request, jsonify
from backend.database import get_db
from backend.services import product_service
from backend.utils.auth import jwt_required

products_bp = Blueprint("products", __name__, url_prefix="/api/products")


def _produto_dict(p):
    return {
        "id": p.id,
        "nome": p.nome,
        "descricao": p.descricao,
        "preco": p.preco,
        "quantidade_estoque": p.quantidade_estoque,
        "categoria": p.categoria
    }


@products_bp.get("/")
@jwt_required
def listar():
    produtos = product_service.listar_produtos(get_db())
    return jsonify([_produto_dict(p) for p in produtos])


@products_bp.post("/")
@jwt_required
def criar():
    dados = request.get_json()
    if not dados or not all(k in dados for k in ("nome", "preco")):
        return jsonify({"erro": "Campos obrigatórios: nome, preco"}), 400
    produto = product_service.criar_produto(get_db(), dados)
    return jsonify(_produto_dict(produto)), 201


@products_bp.get("/<int:produto_id>")
@jwt_required
def buscar(produto_id):
    produto = product_service.buscar_produto(get_db(), produto_id)
    return jsonify(_produto_dict(produto))


@products_bp.put("/<int:produto_id>")
@jwt_required
def atualizar(produto_id):
    dados = request.get_json() or {}
    produto = product_service.atualizar_produto(get_db(), produto_id, dados)
    return jsonify(_produto_dict(produto))


@products_bp.delete("/<int:produto_id>")
@jwt_required
def deletar(produto_id):
    resultado = product_service.deletar_produto(get_db(), produto_id)
    return jsonify(resultado)
