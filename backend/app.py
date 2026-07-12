from flask import Flask, request, jsonify
from flask_cors import CORS
from drowsiness import detect_drowsiness
from database import create_table, save_driver_record, get_records, get_dashboard_stats
from blockchain import save_to_blockchain
from cardano import store_on_cardano

app = Flask(__name__)
CORS(app)
create_table()

@app.route("/")
def home():
    return jsonify(project="DriveSafeChain", status="Backend Running",
                   technology="AI + Cardano Blockchain")

@app.route("/start_detection", methods=["GET", "POST"])
@app.route("/detect", methods=["GET", "POST"])
def start_detection():
    result = detect_drowsiness()
    return jsonify(driver_status=result["status"], confidence=result["confidence"])

@app.route("/save_blockchain", methods=["POST"])
def save_blockchain():
    data = request.get_json(silent=True) or {}
    driver = data.get("driver", "Driver01")
    status = data.get("status", "Drowsy")
    tx_hash = save_to_blockchain(driver, status)
    record_id = save_driver_record(driver, status, tx_hash)
    return jsonify(message="Record Saved", database_id=record_id,
                   transaction_hash=tx_hash)

@app.route("/cardano", methods=["GET"])
def cardano_status():
    result = store_on_cardano("System", "Status Check")
    return jsonify(status="Connected (simulation)", network=result["network"],
                   hash=result["hash"], transaction_id=result["transaction_id"])

@app.route("/get_records")
def records():
    return jsonify(get_records())

@app.route("/dashboard")
def dashboard():
    return jsonify(get_dashboard_stats())

if __name__ == "__main__":
    app.run(debug=True, port=5000)
