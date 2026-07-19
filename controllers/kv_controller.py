from flask import Blueprint, request, Response
from config import (
    PARAM_KEY,
    PARAM_VALUE,
    PARAM_KEY_IS_REQUIRED_MSG,
    PARAM_VALUE_IS_REQUIRED_MSG,
)
from services import kv_manager

storage_api = Blueprint("storage_api", __name__)


@storage_api.route("/get")
def get_variable() -> Response:
    key = request.args.get(PARAM_KEY)
    if not key:
        return Response(PARAM_KEY_IS_REQUIRED_MSG, status=400, mimetype="text/plain")

    result = kv_manager.get_kv(key)
    return Response(result, mimetype="text/plain")


@storage_api.route("/set")
def set_variable() -> Response:
    key = request.args.get(PARAM_KEY)
    if not key:
        return Response(PARAM_KEY_IS_REQUIRED_MSG, status=400, mimetype="text/plain")

    value = request.args.get(PARAM_VALUE)
    if not value:
        return Response(PARAM_VALUE_IS_REQUIRED_MSG, status=400, mimetype="text/plain")

    res = kv_manager.set_kv(key, value)
    return Response(res, mimetype="text/plain")
