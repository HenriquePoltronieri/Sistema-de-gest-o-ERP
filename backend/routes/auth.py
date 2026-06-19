from flask import Blueprint, request, jsonify
from backend.database import get_db
from backend.services import auth_service

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.post("/register")
def register():
    dados = request.get_json()
    if not dados or not all(k in dados for k in ("nome", "email", "senha")):
        return jsonify({"erro": "Campos obrigatórios: nome, email, senha"}), 400
    usuario = auth_service.registrar_usuario(get_db(), dados)
    return jsonify({"id": usuario.id, "nome": usuario.nome, "email": usuario.email}), 201


@auth_bp.post("/login")
def login():
    dados = request.get_json()
    if not dados or not all(k in dados for k in ("email", "senha")):
        return jsonify({"erro": "Campos obrigatórios: email, senha"}), 400
    resultado = auth_service.login_usuario(get_db(), dados)
    return jsonify(resultado)
