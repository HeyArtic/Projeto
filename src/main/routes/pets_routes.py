from flask import Blueprint, jsonify
from src.main.composer.pet_lister_composer import pet_lister_composer
from src.main.composer.pet_deleter_composer import pet_deleter_composer
from src.http_types.http_request import HttpRequest

from src.errors.handle_error import handle_error

bp = Blueprint("pets_routes", __name__)

@bp.route("/pets", methods=["GET"])
def list_pets():
    try:
        view = pet_lister_composer()
        http_request = HttpRequest()
        http_response = view.handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as e:
        http_response = handle_error(e)
        return jsonify(http_response.body), http_response.status_code

@bp.route("/pets/<name>", methods=['DELETE'])
def delete_pet(name):
    try:
        view = pet_deleter_composer()
        http_request = HttpRequest(param={"name": name})
        http_response = view.handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as e:
        http_response = handle_error(e)
        return jsonify(http_response.body), http_response.status_code
  
