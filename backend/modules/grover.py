"""
Grover's Quantum Search Algorithm - NumPy simulation
Demonstrates O(√N) quantum speedup over O(N) classical search
"""
import numpy as np
import time


def simulate_grover(target: str = '11', shots: int = 1000) -> dict:
    """
    Simulate Grover's algorithm for 2-qubit search.
    Returns probability distribution and circuit info.
    """
    t0 = time.time()

    states_2q = ['00', '01', '10', '11']
    n_states = len(states_2q)
    target_idx = states_2q.index(target)

    # Initialize uniform superposition
    psi = np.ones(n_states) / np.sqrt(n_states)

    # Optimal number of Grover iterations for 2-qubit: 1
    n_iterations = max(1, int(np.floor(np.pi / 4 * np.sqrt(n_states))))

    amplitude_history = [psi.tolist()]

    for _ in range(n_iterations):
        # Oracle: flip sign of target state
        psi[target_idx] *= -1

        # Diffusion operator: 2|ψ⟩⟨ψ| - I
        mean_amp = np.mean(psi)
        psi = 2 * mean_amp - psi
        psi[target_idx] = 2 * mean_amp - psi[target_idx]

        # Re-apply oracle sign flip effect
        psi_new = np.ones(n_states) / np.sqrt(n_states)
        psi_new[target_idx] *= -1
        mean_amp = np.mean(psi_new)
        psi_new = 2 * mean_amp - psi_new

        amplitude_history.append(psi_new.tolist())
        psi = psi_new

    # Probabilities from amplitudes
    probabilities = (psi ** 2).tolist()
    # Normalize
    total_prob = sum(probabilities)
    probabilities = [p / total_prob for p in probabilities]

    # Simulate measurement shots
    measured = np.random.choice(states_2q, size=shots, p=probabilities)
    counts = {s: int(np.sum(measured == s)) for s in states_2q}

    target_count = counts[target]
    success_rate = target_count / shots * 100

    # Classical comparison
    classical_expected = shots / n_states
    quantum_speedup = np.sqrt(n_states)

    # Circuit description
    circuit_steps = [
        {"step": 1, "gates": ["H", "H"], "description": "Initialize superposition"},
        {"step": 2, "gates": ["Oracle"], "description": f"Mark target |{target}⟩"},
        {"step": 3, "gates": ["Diffusion"], "description": "Amplify target amplitude"},
        {"step": 4, "gates": ["M", "M"], "description": "Measure result"}
    ]

    elapsed = (time.time() - t0) * 1000

    return {
        "target": target,
        "shots": shots,
        "n_states": n_states,
        "n_iterations": n_iterations,
        "probabilities": {s: round(p, 4) for s, p in zip(states_2q, probabilities)},
        "counts": counts,
        "target_count": target_count,
        "success_rate": round(success_rate, 2),
        "classical_expected": round(classical_expected, 1),
        "quantum_speedup": f"√{n_states} = {quantum_speedup:.2f}x",
        "amplitude_history": amplitude_history,
        "circuit_steps": circuit_steps,
        "elapsed_ms": round(elapsed, 2)
    }
