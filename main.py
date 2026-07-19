from flask import Flask, Response
from config import HOST, PORT, DEBUG

app = Flask(__name__)

@app.route("/")
def index() -> Response:
    return Response("Hello, World!", mimetype="text/plain")

if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=DEBUG)
