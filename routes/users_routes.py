from flask import Blueprint, request, jsonify

from controllers.users_controller import (
    get_users,
    create_user,
    get_user_by_id,
    update_user,
    delete_user
)

users_bp = Blueprint("users", __name__)


@users_bp.route("/users", methods=["GET"])
def list_users():
    return jsonify({
        "data": get_users()
    }), 200


@users_bp.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()

    if not data:
        return jsonify({
            "error": "O corpo da requisição deve conter dados em JSON."
        }), 400

    if not data.get("name") or not data.get("email"):
        return jsonify({
            "error": "Os campos 'name' e 'email' são obrigatórios."
        }), 400

    user = create_user(data)

    return jsonify({
        "data": user
    }), 201


@users_bp.route("/users/<int:user_id>", methods=["GET"])
def find_user(user_id):
    user = get_user_by_id(user_id)

    if user is None:
        return jsonify({
            "error": "Usuário não encontrado."
        }), 404

    return jsonify({
        "data": user
    }), 200


@users_bp.route("/users/<int:user_id>", methods=["PUT"])
def edit_user(user_id):
    data = request.get_json()

    if not data:
        return jsonify({
            "error": "O corpo da requisição deve conter dados em JSON."
        }), 400

    if not data.get("name") or not data.get("email"):
        return jsonify({
            "error": "Os campos 'name' e 'email' são obrigatórios."
        }), 400

    user = update_user(user_id, data)

    if user is None:
        return jsonify({
            "error": "Usuário não encontrado."
        }), 404

    return jsonify({
        "data": user
    }), 200


@users_bp.route("/users/<int:user_id>", methods=["DELETE"])
def remove_user(user_id):
    deleted = delete_user(user_id)

    if not deleted:
        return jsonify({
            "error": "Usuário não encontrado."
        }), 404

    return "", 204