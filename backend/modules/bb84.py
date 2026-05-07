"""
BB84 Quantum Key Distribution Protocol - NumPy simulation
"""
import numpy as np
import time


def simulate_bb84(key_length: int = 8, eavesdrop: bool = False) -> dict:
    """
    Simulate BB84 QKD protocol.
    Returns full protocol data for visualization.
    """
    t0 = time.time()

    # Alice's random bits and bases (0=Z/rectilinear, 1=X/diagonal)
    alice_bits = np.random.randint(2, size=key_length).tolist()
    alice_bases = np.random.randint(2, size=key_length).tolist()

    # Bob's random measurement bases
    bob_bases = np.random.randint(2, size=key_length).tolist()

    # Quantum transmission with optional eavesdropper
    bob_results = []
    eavesdrop_bases = np.random.randint(2, size=key_length).tolist() if eavesdrop else None

    for i in range(key_length):
        # Simulate quantum state preparation and measurement
        if eavesdrop and eavesdrop_bases:
            # Eve intercepts and measures
            if eavesdrop_bases[i] == alice_bases[i]:
                # Eve measures in correct basis — no disturbance
                intercepted_bit = alice_bits[i]
            else:
                # Eve measures in wrong basis — 50% chance of error
                intercepted_bit = np.random.randint(2)

            # Eve re-prepares the state for Bob
            if bob_bases[i] == eavesdrop_bases[i]:
                bob_results.append(intercepted_bit)
            else:
                bob_results.append(np.random.randint(2))
        else:
            # No eavesdropping
            if bob_bases[i] == alice_bases[i]:
                # Same basis — perfect measurement
                bob_results.append(alice_bits[i])
            else:
                # Different basis — random result
                bob_results.append(np.random.randint(2))

    # Basis reconciliation
    shared_key = []
    matching_indices = []
    for i in range(key_length):
        if alice_bases[i] == bob_bases[i]:
            shared_key.append(alice_bits[i])
            matching_indices.append(i)

    # Error analysis (QBER)
    errors = 0
    if matching_indices:
        for idx in matching_indices:
            if alice_bits[idx] != bob_results[idx]:
                errors += 1
    qber = (errors / len(matching_indices) * 100) if matching_indices else 0

    # Generate circuit descriptions for display
    circuits = []
    for i in range(min(4, key_length)):
        bit = alice_bits[i]
        basis = alice_bases[i]
        gates = []
        if bit == 1:
            gates.append("X")
        if basis == 1:
            gates.append("H")
        gates.append("M")
        circuits.append({
            "qubit": i,
            "gates": gates,
            "alice_basis": "Z" if alice_bases[i] == 0 else "X",
            "bob_basis": "Z" if bob_bases[i] == 0 else "X",
            "matched": i in matching_indices
        })

    elapsed = (time.time() - t0) * 1000

    return {
        "alice_bits": alice_bits,
        "alice_bases": ["Z" if b == 0 else "X" for b in alice_bases],
        "bob_bases": ["Z" if b == 0 else "X" for b in bob_bases],
        "bob_results": bob_results,
        "shared_key": shared_key,
        "matching_indices": matching_indices,
        "key_length": key_length,
        "efficiency": round(len(shared_key) / key_length * 100, 1),
        "qber": round(qber, 2),
        "eavesdropped": eavesdrop,
        "circuits": circuits,
        "elapsed_ms": round(elapsed, 2),
        "security_status": "COMPROMISED" if qber > 11 else "SECURE"
    }
