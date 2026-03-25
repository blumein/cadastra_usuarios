from flask import Blueprint, request, jsonify
from services.usuarios_service import (
    listar_usuarios,
    criar_usuario,
    editar_usuario,
    remove_usuario,
)

usuarios_bp = Blueprint("usuarios", __name__)


@usuarios_bp.route("/usuarios", methods=["GET"])
def get_usuarios():
    return listar_usuarios()


@usuarios_bp.route("/usuarios", methods=["POST"])
def post_usuarios():
    dados = request.json
    usuario = criar_usuario(dados)
    return jsonify(usuario), 201


@usuarios_bp.route("/usuarios/<init:id>", methods=["PUT"])
def put_usuarios(id):
    dados = request.json
    usuario = editar_usuario(id, dados)

    if not usuario:
        return jsonify({"erro": "usuario nao encontrado"}), 404

    return jsonify(usuario), 200


@usuarios_bp.route("/usuarios/<init:id>", methods=["DELETE"])
def delete_usuario(id):
    delete = remove_usuario(id)

    if not delete:
        return jsonify({"erro": "usuario nao encontrado"}), 404

    return jsonify({"mensagem": "Usuário removido"}), 200
