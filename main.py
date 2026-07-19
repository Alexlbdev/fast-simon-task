import datetime
from flask import Flask, render_template
from config import HOST, PORT, DEBUG

app = Flask(__name__)


@app.route("/")
def root():
    # Use static information to inflate the template.
    dummy_times = [
        datetime.datetime(2018, 1, 1, 10, 0, 0),
        datetime.datetime(2018, 1, 2, 10, 30, 0),
        datetime.datetime(2018, 1, 3, 11, 0, 0),
    ]

    return render_template("index.html", times=dummy_times)


if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=DEBUG)
