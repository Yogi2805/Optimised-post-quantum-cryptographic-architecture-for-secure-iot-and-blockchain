"""
PQC IoT-Blockchain Backend — Flask REST API
"""
from flask import Flask, request, jsonify
from flask_cors import CORS

from modules.bb84 import simulate_bb84
from modules.qrng import generate_qrng
from modules.entanglement import simulate_entanglement
from modules.grover import simulate_grover
from modules.lattice import simulate_lattice_encryption
from modules.blockchain import get_blockchain, add_block, verify_chain, reset_blockchain
from modules.performance import get_performance_data

app = Flask(__name__)
CORS(app, origins=["http://localhost:5173", "http://localhost:3000"])


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "PQC Backend"})


# ── BB84 ──────────────────────────────────────────────────────
@app.route("/api/bb84", methods=["POST"])
def bb84():
    data = request.get_json(silent=True) or {}
    key_length = int(data.get("key_length", 8))
    eavesdrop = bool(data.get("eavesdrop", False))
    key_length = max(4, min(32, key_length))
    return jsonify(simulate_bb84(key_length, eavesdrop))


# ── QRNG ──────────────────────────────────────────────────────
@app.route("/api/qrng", methods=["POST"])
def qrng():
    data = request.get_json(silent=True) or {}
    num_bits = int(data.get("num_bits", 8))
    num_samples = int(data.get("num_samples", 10))
    num_bits = max(4, min(16, num_bits))
    num_samples = max(1, min(100, num_samples))
    return jsonify(generate_qrng(num_bits, num_samples))


# ── Entanglement ───────────────────────────────────────────────
@app.route("/api/entanglement", methods=["POST"])
def entanglement():
    data = request.get_json(silent=True) or {}
    shots = int(data.get("shots", 100))
    shots = max(10, min(1000, shots))
    return jsonify(simulate_entanglement(shots))


# ── Grover ────────────────────────────────────────────────────
@app.route("/api/grover", methods=["POST"])
def grover():
    data = request.get_json(silent=True) or {}
    target = data.get("target", "11")
    shots = int(data.get("shots", 1000))
    if target not in ["00", "01", "10", "11"]:
        target = "11"
    shots = max(100, min(5000, shots))
    return jsonify(simulate_grover(target, shots))


# ── Lattice Encryption ─────────────────────────────────────────
@app.route("/api/lattice/encrypt", methods=["POST"])
def lattice_encrypt():
    data = request.get_json(silent=True) or {}
    message = int(data.get("message", 42))
    n = int(data.get("n", 16))
    q = int(data.get("q", 257))
    message = max(0, min(255, message))
    n = 16 if n not in [8, 16, 32] else n
    q = 257 if q not in [127, 257, 521] else q
    return jsonify(simulate_lattice_encryption(message, n, q))


# ── Blockchain ─────────────────────────────────────────────────
@app.route("/api/blockchain", methods=["GET"])
def blockchain_get():
    return jsonify(get_blockchain())


@app.route("/api/blockchain/add", methods=["POST"])
def blockchain_add():
    data = request.get_json(silent=True) or {}
    block_data = data.get("data", "IoT Sensor Reading")
    iot_payload = data.get("iot_payload", None)
    new_block = add_block(block_data, iot_payload)
    return jsonify(new_block)


@app.route("/api/blockchain/verify", methods=["GET"])
def blockchain_verify():
    return jsonify(verify_chain())


@app.route("/api/blockchain/reset", methods=["POST"])
def blockchain_reset():
    return jsonify(reset_blockchain())


# ── Performance ────────────────────────────────────────────────
@app.route("/api/performance", methods=["GET"])
def performance():
    return jsonify(get_performance_data())


if __name__ == "__main__":
    print("🔐 PQC Backend starting on http://localhost:5000")
    app.run(debug=True, port=5000, host="0.0.0.0")
