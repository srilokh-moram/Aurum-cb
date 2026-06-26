from flask import Flask, jsonify
import threading
import os

app = Flask(__name__)

FLAG_FILE = os.path.join(os.path.dirname(__file__), "..", "buying_enabled.flag")


def is_buying_enabled():
    return os.path.exists(FLAG_FILE)


def _set_buying(enabled):
    if enabled:
        open(FLAG_FILE, "w").close()
    else:
        if os.path.exists(FLAG_FILE):
            os.remove(FLAG_FILE)


@app.route("/buy/on")
def buy_on():
    _set_buying(True)
    return jsonify({"buying": True, "message": "Buying ENABLED"})


@app.route("/buy/off")
def buy_off():
    _set_buying(False)
    return jsonify({"buying": False, "message": "Buying DISABLED"})


@app.route("/status")
def status():
    return jsonify({"buying": is_buying_enabled()})


def start_control_server(port=5000):
    thread = threading.Thread(
        target=lambda: app.run(host="0.0.0.0", port=port, use_reloader=False),
        daemon=True
    )
    thread.start()
