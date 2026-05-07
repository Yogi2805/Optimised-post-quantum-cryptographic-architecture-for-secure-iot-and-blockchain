"""Performance comparison data for Classical vs Post-Quantum cryptography"""


def get_performance_data() -> dict:
    algorithms = [
        {"name": "RSA-2048", "type": "Classical", "key_size_bits": 2048,
         "quantum_safe": False, "keygen_ms": 120, "encrypt_ms": 8, "decrypt_ms": 42,
         "security_bits": 112, "nist_standard": False},
        {"name": "ECC-256", "type": "Classical", "key_size_bits": 256,
         "quantum_safe": False, "keygen_ms": 2, "encrypt_ms": 1, "decrypt_ms": 1,
         "security_bits": 128, "nist_standard": False},
        {"name": "CRYSTALS-Kyber", "type": "Post-Quantum", "key_size_bits": 1568,
         "quantum_safe": True, "keygen_ms": 0.5, "encrypt_ms": 0.6, "decrypt_ms": 0.5,
         "security_bits": 128, "nist_standard": True},
        {"name": "NTRU", "type": "Post-Quantum", "key_size_bits": 1140,
         "quantum_safe": True, "keygen_ms": 1.2, "encrypt_ms": 0.8, "decrypt_ms": 0.7,
         "security_bits": 128, "nist_standard": False},
        {"name": "CRYSTALS-Dilithium", "type": "Post-Quantum", "key_size_bits": 2528,
         "quantum_safe": True, "keygen_ms": 0.8, "encrypt_ms": 2.1, "decrypt_ms": 1.4,
         "security_bits": 128, "nist_standard": True},
        {"name": "BB84 QKD", "type": "Quantum", "key_size_bits": 128,
         "quantum_safe": True, "keygen_ms": 50, "encrypt_ms": 0, "decrypt_ms": 0,
         "security_bits": 128, "nist_standard": False},
        {"name": "AES-256", "type": "Symmetric", "key_size_bits": 256,
         "quantum_safe": True, "keygen_ms": 0.01, "encrypt_ms": 0.1, "decrypt_ms": 0.1,
         "security_bits": 256, "nist_standard": True},
    ]

    timeline = [
        {"year": 2020, "qubits": 65, "rsa_safe": True, "pqc_safe": True},
        {"year": 2025, "qubits": 1000, "rsa_safe": True, "pqc_safe": True},
        {"year": 2030, "qubits": 10000, "rsa_safe": False, "pqc_safe": True},
        {"year": 2035, "qubits": 100000, "rsa_safe": False, "pqc_safe": True},
        {"year": 2040, "qubits": 1000000, "rsa_safe": False, "pqc_safe": True},
    ]

    threat_matrix = {
        "shors_algorithm": ["RSA-2048", "ECC-256", "DH-2048", "DSA"],
        "grovers_algorithm": ["AES-128", "SHA-256"],
        "quantum_safe": ["CRYSTALS-Kyber", "NTRU", "SPHINCS+", "AES-256", "SHA-3"]
    }

    nist_standards = [
        {"name": "CRYSTALS-Kyber", "purpose": "Key Encapsulation (KEM)", "basis": "Lattice (Module-LWE)", "status": "FIPS 203"},
        {"name": "CRYSTALS-Dilithium", "purpose": "Digital Signatures", "basis": "Lattice (Module-LWE)", "status": "FIPS 204"},
        {"name": "FALCON", "purpose": "Digital Signatures", "basis": "Lattice (NTRU)", "status": "FIPS 206"},
        {"name": "SPHINCS+", "purpose": "Digital Signatures", "basis": "Hash-based", "status": "FIPS 205"},
    ]

    return {
        "algorithms": algorithms,
        "timeline": timeline,
        "threat_matrix": threat_matrix,
        "nist_standards": nist_standards
    }
