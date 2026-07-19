from flask import Flask, Response
from config import HOST, PORT, DEBUG
from controllers.kv_controller import storage_api

app = Flask(__name__)

app.register_blueprint(storage_api)


@app.route("/")
def index() -> Response:
    return Response(
        "Simple GAE DB is running.\n"
        "Available endpoints: /get, /set",
        mimetype="text/plain"
    )


@app.errorhandler(404)
def not_found(_: Exception) -> Response:
    return Response("Not Found", status=404, mimetype="text/plain")


@app.errorhandler(500)
def internal_error(_: Exception) -> Response:
    return Response("Internal Server Error", status=500, mimetype="text/plain")


if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=DEBUG)
