"""
Quantum Random Number Generator (QRNG) - NumPy simulation
Simulates Hadamard-gate superposition collapse for randomness
"""
import numpy as np
import hashlib
import os
import time
from collections import Counter


def generate_qrng(num_bits: int = 8, num_samples: int = 10) -> dict:
    """
    Generate quantum random numbers using simulated Hadamard superposition.
    Uses OS entropy + SHA3-256 expansion (cryptographically strong).
    """
    t0 = time.time()

    samples = []
    for _ in range(num_samples):
        # Simulate quantum Hadamard + collapse using OS-level entropy
        entropy_seed = os.urandom(num_bits)
        # SHA3-256 expansion for cryptographic quality
        expanded = hashlib.sha3_256(entropy_seed).digest()
        bits = []
        for byte in expanded[:num_bits]:
            # Each byte gives one random bit via threshold (simulates qubit collapse)
            bits.append(1 if byte > 127 else 0)
        samples.append(bits[:num_bits])

    # Bit distribution analysis
    all_bits = [b for sample in samples for b in sample]
    count_0 = all_bits.count(0)
    count_1 = all_bits.count(1)
    total = len(all_bits)

    # Chi-square test for uniformity
    expected = total / 2
    chi_sq = ((count_0 - expected) ** 2 + (count_1 - expected) ** 2) / expected
    entropy_quality = "EXCELLENT" if chi_sq < 3.84 else "GOOD" if chi_sq < 6.63 else "FAIR"

    # Decimal values for each sample
    decimal_values = [int(''.join(map(str, s)), 2) for s in samples]

    # Run length analysis (randomness test)
    runs = 1
    for i in range(1, len(all_bits)):
        if all_bits[i] != all_bits[i - 1]:
            runs += 1
    expected_runs = (2 * count_0 * count_1) / total + 1 if total > 0 else 0
    runs_ok = abs(runs - expected_runs) < (2 * np.sqrt(2 * count_0 * count_1 * (2 * count_0 * count_1 - total) / (total ** 2 * (total - 1) + 1e-9)))

    # Circuit description (Hadamard on each qubit then measure)
    circuit_steps = []
    for i in range(num_bits):
        circuit_steps.append({"qubit": i, "gates": ["H", "M"]})

    elapsed = (time.time() - t0) * 1000

    return {
        "samples": [{"binary": ''.join(map(str, s)), "decimal": int(''.join(map(str, s)), 2)} for s in samples],
        "num_bits": num_bits,
        "num_samples": num_samples,
        "distribution": {"zeros": count_0, "ones": count_1, "total": total},
        "proportion_ones": round(count_1 / total, 4) if total > 0 else 0,
        "chi_square": round(chi_sq, 4),
        "entropy_quality": entropy_quality,
        "runs_test_passed": bool(runs_ok),
        "circuit_steps": circuit_steps,
        "decimal_values": decimal_values,
        "elapsed_ms": round(elapsed, 2)
    }
