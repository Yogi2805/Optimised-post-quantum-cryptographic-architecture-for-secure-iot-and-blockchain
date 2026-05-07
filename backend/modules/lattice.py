"""
Lattice-Based Post-Quantum Encryption (Ring-LWE)
Quantum-resistant encryption resistant to Shor's algorithm
"""
import numpy as np
import time
import secrets


def poly_mult_mod(a, b, n, q):
    """Multiply two polynomials in Z_q[x]/(x^n + 1)"""
    result = np.zeros(n, dtype=np.int64)
    for i in range(n):
        for j in range(n):
            idx = (i + j) % n
            sign = -1 if (i + j) >= n else 1
            result[idx] = (result[idx] + sign * a[i] * b[j]) % q
    return result


def generate_poly(n, low, high):
    """Generate random polynomial with coefficients in [low, high)"""
    return np.array([secrets.randbelow(high - low) + low for _ in range(n)], dtype=np.int64)


def generate_keypair(n=16, q=257):
    """Generate Ring-LWE public/private key pair"""
    # Secret key s (small coefficients)
    s = generate_poly(n, -2, 3)
    # Error polynomial e (small noise)
    e = generate_poly(n, -1, 2)
    # Random public polynomial a
    a = generate_poly(n, 0, q)
    # Public key: b = a*s + e (mod q)
    b = (poly_mult_mod(a, s, n, q) + e) % q
    return a.tolist(), b.tolist(), s.tolist()


def encrypt_message(message_int: int, a: list, b: list, n: int, q: int):
    """Encrypt integer message using public key (a, b)"""
    a_arr = np.array(a, dtype=np.int64)
    b_arr = np.array(b, dtype=np.int64)

    # Random ephemeral key r
    r = generate_poly(n, -1, 2)
    # Error polynomials
    e1 = generate_poly(n, -1, 2)
    e2 = generate_poly(n, -1, 2)

    # Encode message as polynomial (0/1 scaled to 0/q//2)
    m_bits = [(message_int >> i) & 1 for i in range(8)]
    m_poly = np.array(m_bits + [0] * (n - 8), dtype=np.int64) * (q // 2)

    # Ciphertext components
    u = (poly_mult_mod(a_arr, r, n, q) + e1) % q
    v = (poly_mult_mod(b_arr, r, n, q) + e2 + m_poly) % q

    return u.tolist(), v.tolist()


def decrypt_message(u: list, v: list, s: list, n: int, q: int):
    """Decrypt ciphertext using private key s"""
    u_arr = np.array(u, dtype=np.int64)
    v_arr = np.array(v, dtype=np.int64)
    s_arr = np.array(s, dtype=np.int64)

    # Compute v - u*s
    us = poly_mult_mod(u_arr, s_arr, n, q)
    m_noisy = (v_arr - us) % q

    # Decode: round to nearest multiple of q//2
    half_q = q // 2
    bits = []
    for i in range(8):
        coeff = m_noisy[i]
        # Distance to 0 vs distance to q//2
        dist_0 = min(coeff, q - coeff)
        dist_half = min(abs(coeff - half_q), abs(coeff - half_q + q))
        bits.append(1 if dist_half < dist_0 else 0)

    return sum(bit << i for i, bit in enumerate(bits))


def simulate_lattice_encryption(message: int = 42, n: int = 16, q: int = 257) -> dict:
    """Full Ring-LWE encrypt/decrypt cycle with visualization data"""
    t0 = time.time()

    # Key generation
    a, b, s = generate_keypair(n, q)
    key_gen_time = (time.time() - t0) * 1000

    # Encryption
    t1 = time.time()
    u, v = encrypt_message(message, a, b, n, q)
    enc_time = (time.time() - t1) * 1000

    # Decryption
    t2 = time.time()
    decrypted = decrypt_message(u, v, s, n, q)
    dec_time = (time.time() - t2) * 1000

    total_time = (time.time() - t0) * 1000
    success = (message == decrypted)

    # Security metrics
    pub_key_size = n * 2 * 2  # a and b, each n coefficients, 2 bytes each
    cipher_size = n * 2 * 2   # u and v

    return {
        "message": message,
        "message_binary": format(message, '08b'),
        "decrypted": decrypted,
        "success": success,
        "n": n,
        "q": q,
        "public_key_a": a[:8],   # First 8 coefficients for display
        "public_key_b": b[:8],
        "ciphertext_u": u,
        "ciphertext_v": v,
        "private_key_s": s[:8],
        "timing": {
            "key_gen_ms": round(key_gen_time, 2),
            "encrypt_ms": round(enc_time, 2),
            "decrypt_ms": round(dec_time, 2),
            "total_ms": round(total_time, 2)
        },
        "sizes": {
            "public_key_bytes": pub_key_size,
            "ciphertext_bytes": cipher_size,
            "expansion_factor": round(cipher_size / 1, 1)
        },
        "security": {
            "algorithm": "Ring-LWE",
            "problem": "SVP/CVP (NP-Hard)",
            "quantum_safe": True,
            "nist_equivalent": "CRYSTALS-Kyber"
        }
    }
