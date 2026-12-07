from flask import Flask, render_template, jsonify, request
from simulator import run_scenario, get_state, reset_state

app = Flask(__name__)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.get("/api/state")
def state():
    return jsonify(get_state())

@app.post("/api/simulate")
def simulate():
    data = request.get_json(silent=True) or {}
    scenario = data.get("scenario", "evil_twin")
    try:
        result = run_scenario(scenario)
        return jsonify({"ok": True, "result": result, "state": get_state()})
    except ValueError as exc:
        return jsonify({"ok": False, "error": str(exc)}), 400

@app.post("/api/reset")
def reset():
    reset_state()
    return jsonify({"ok": True, "state": get_state()})

if __name__ == "__main__":
    app.run(debug=True)
