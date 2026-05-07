"""
Quantum-Safe Blockchain with Post-Quantum Signatures
Uses SHA3-256 hashing + lattice-based signature simulation
"""
import hashlib
import time
import secrets
import json
from datetime import datetime

_blockchain = []


def _init_blockchain():
    global _blockchain
    if not _blockchain:
        genesis = {
            "index": 0,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "data": "Genesis Block — Quantum-Resistant Chain Initialized",
            "previous_hash": "0" * 64,
            "hash": hashlib.sha3_256(b"Genesis Block").hexdigest(),
            "nonce": 0,
            "quantum_signature": "N/A",
            "signature_scheme": "N/A",
            "verified": True,
            "iot_data": None
        }
        _blockchain.append(genesis)


def _generate_quantum_nonce():
    return int.from_bytes(secrets.token_bytes(4), 'big')


def _lattice_sign(data: str) -> str:
    seed = hashlib.sha3_256(data.encode()).digest()
    sig = hashlib.sha3_512(seed + secrets.token_bytes(32)).digest()
    return sig.hex()[:64]


def get_blockchain() -> dict:
    _init_blockchain()
    return {
        "chain": _blockchain,
        "length": len(_blockchain),
        "is_valid": _verify_chain_internal()
    }


def add_block(data: str, iot_payload: dict = None) -> dict:
    _init_blockchain()
    t0 = time.time()
    prev_block = _blockchain[-1]
    index = len(_blockchain)
    timestamp = datetime.utcnow().isoformat() + "Z"
    nonce = _generate_quantum_nonce()

    block_content = json.dumps({
        "index": index, "timestamp": timestamp,
        "data": data, "previous_hash": prev_block["hash"], "nonce": nonce
    }, sort_keys=True)

    block_hash = hashlib.sha3_256(block_content.encode()).hexdigest()
    quantum_sig = _lattice_sign(block_hash + timestamp)

    new_block = {
        "index": index,
        "timestamp": timestamp,
        "data": data,
        "previous_hash": prev_block["hash"],
        "hash": block_hash,
        "nonce": nonce,
        "quantum_signature": quantum_sig[:32] + "...",
        "signature_scheme": "Dilithium-sim (SHA3-512)",
        "verified": True,
        "iot_data": iot_payload,
        "mining_time_ms": round((time.time() - t0) * 1000, 2)
    }
    _blockchain.append(new_block)
    return new_block


def verify_chain() -> dict:
    _init_blockchain()
    return _verify_chain_internal(detailed=True)


def _verify_chain_internal(detailed=False):
    if len(_blockchain) <= 1:
        return True if not detailed else {"valid": True, "errors": [], "blocks_checked": 1}

    errors = []
    for i in range(1, len(_blockchain)):
        curr = _blockchain[i]
        prev = _blockchain[i - 1]
        if curr["previous_hash"] != prev["hash"]:
            errors.append(f"Block {i}: hash chain broken")
        block_content = json.dumps({
            "index": curr["index"], "timestamp": curr["timestamp"],
            "data": curr["data"], "previous_hash": curr["previous_hash"], "nonce": curr["nonce"]
        }, sort_keys=True)
        if curr["hash"] != hashlib.sha3_256(block_content.encode()).hexdigest():
            errors.append(f"Block {i}: hash invalid")

    if detailed:
        return {"valid": len(errors) == 0, "errors": errors, "blocks_checked": len(_blockchain)}
    return len(errors) == 0


def reset_blockchain() -> dict:
    global _blockchain
    _blockchain = []
    _init_blockchain()
    return {"message": "Blockchain reset", "chain": _blockchain}
