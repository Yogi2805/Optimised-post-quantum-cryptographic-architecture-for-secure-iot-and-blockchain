"""
PQC IoT-Blockchain Backend — FastAPI REST API
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Optional

from modules.bb84 import simulate_bb84
from modules.qrng import generate_qrng
from modules.entanglement import simulate_entanglement
from modules.grover import simulate_grover
from modules.lattice import simulate_lattice_encryption
from modules.blockchain import get_blockchain, add_block, verify_chain, reset_blockchain
from modules.performance import get_performance_data

app = FastAPI(title="PQC Backend", version="1.0.0")

# Enable CORS for all origins (development)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods
    allow_headers=["*"],  # Allow all headers
)


# ── Request Models ────────────────────────────────────────────
class BB84Request(BaseModel):
    key_length: int = Field(default=8, ge=4, le=32)
    eavesdrop: bool = Field(default=False)


class QRNGRequest(BaseModel):
    num_bits: int = Field(default=8, ge=4, le=16)
    num_samples: int = Field(default=10, ge=1, le=100)


class EntanglementRequest(BaseModel):
    shots: int = Field(default=100, ge=10, le=1000)


class GroverRequest(BaseModel):
    target: str = Field(default="11")
    shots: int = Field(default=1000, ge=100, le=5000)


class LatticeRequest(BaseModel):
    message: int = Field(default=42, ge=0, le=255)
    n: int = Field(default=16)
    q: int = Field(default=257)


class BlockchainAddRequest(BaseModel):
    data: str = Field(default="IoT Sensor Reading")
    iot_payload: Optional[dict] = None


# ── Health Check ──────────────────────────────────────────────
@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "PQC Backend"}


# ── BB84 ──────────────────────────────────────────────────────
@app.post("/api/bb84")
async def bb84(request: BB84Request):
    return simulate_bb84(request.key_length, request.eavesdrop)


# ── QRNG ──────────────────────────────────────────────────────
@app.post("/api/qrng")
async def qrng(request: QRNGRequest):
    return generate_qrng(request.num_bits, request.num_samples)


# ── Entanglement ───────────────────────────────────────────────
@app.post("/api/entanglement")
async def entanglement(request: EntanglementRequest):
    return simulate_entanglement(request.shots)


# ── Grover ────────────────────────────────────────────────────
@app.post("/api/grover")
async def grover(request: GroverRequest):
    target = request.target if request.target in ["00", "01", "10", "11"] else "11"
    return simulate_grover(target, request.shots)


# ── Lattice Encryption ─────────────────────────────────────────
@app.post("/api/lattice/encrypt")
async def lattice_encrypt(request: LatticeRequest):
    n = request.n if request.n in [8, 16, 32] else 16
    q = request.q if request.q in [127, 257, 521] else 257
    return simulate_lattice_encryption(request.message, n, q)


# ── Blockchain ─────────────────────────────────────────────────
@app.get("/api/blockchain")
async def blockchain_get():
    return get_blockchain()


@app.post("/api/blockchain/add")
async def blockchain_add(request: BlockchainAddRequest):
    new_block = add_block(request.data, request.iot_payload)
    return new_block


@app.get("/api/blockchain/verify")
async def blockchain_verify():
    return verify_chain()


@app.post("/api/blockchain/reset")
async def blockchain_reset():
    return reset_blockchain()


# ── Performance ────────────────────────────────────────────────
@app.get("/api/performance")
async def performance():
    return get_performance_data()


if __name__ == "__main__":
    import uvicorn
    print("🔐 PQC Backend (FastAPI) starting on http://0.0.0.0:5000")
    uvicorn.run(app, host="0.0.0.0", port=5000)

