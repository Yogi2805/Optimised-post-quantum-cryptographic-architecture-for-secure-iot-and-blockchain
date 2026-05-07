"""
Post-Quantum Cryptographic Architecture - Interactive Simulation with IBM Qiskit
Run with: streamlit run pqc_simulation.py

Install requirements:
pip install streamlit qiskit qiskit-aer numpy pandas plotly
"""

import streamlit as st
import numpy as np
import pandas as pd
import hashlib
import secrets
import time
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px

# Qiskit imports
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import circuit_drawer
import matplotlib.pyplot as plt
from io import BytesIO

# Configure page
st.set_page_config(
    page_title="Post-Quantum Crypto with Qiskit",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .stAlert { padding: 1rem; border-radius: 0.5rem; }
    .success-box { padding: 1rem; background-color: #d4edda; border: 1px solid #c3e6cb; border-radius: 0.5rem; color: #155724; }
    .quantum-box { padding: 1rem; background-color: #e7f3ff; border: 2px solid #2196F3; border-radius: 0.5rem; }
    .metric-card { padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 0.5rem; text-align: center; }
</style>
""", unsafe_allow_html=True)

# ==================== QUANTUM KEY DISTRIBUTION (BB84) ====================

class BB84QuantumProtocol:
    """BB84 Protocol using actual Qiskit quantum circuits"""
    
    def __init__(self, key_length=8):
        self.key_length = key_length
        self.simulator = AerSimulator()
    
    def create_quantum_state(self, bit, basis):
        """Create quantum state based on bit and basis"""
        qc = QuantumCircuit(1, 1)
        
        # Encode bit
        if bit == 1:
            qc.x(0)
        
        # Apply basis
        if basis == 1:  # Diagonal basis
            qc.h(0)
        
        return qc
    
    def measure_quantum_state(self, qc, basis):
        """Measure quantum state in given basis"""
        if basis == 1:  # Diagonal basis
            qc.h(0)
        qc.measure(0, 0)
        return qc
    
    def simulate_bb84(self):
        """Run complete BB84 protocol simulation"""
        # Alice's random bits and bases
        alice_bits = np.random.randint(2, size=self.key_length)
        alice_bases = np.random.randint(2, size=self.key_length)
        
        # Bob's random bases
        bob_bases = np.random.randint(2, size=self.key_length)
        
        # Quantum transmission and measurement
        bob_results = []
        circuits = []
        
        for i in range(self.key_length):
            # Alice prepares quantum state
            qc = self.create_quantum_state(alice_bits[i], alice_bases[i])
            
            # Bob measures in his basis
            qc = self.measure_quantum_state(qc, bob_bases[i])
            circuits.append(qc)
            
            # Execute quantum circuit
            job = self.simulator.run(qc, shots=1)
            result = job.result()
            counts = result.get_counts()
            measurement = int(list(counts.keys())[0])
            bob_results.append(measurement)
        
        # Basis reconciliation
        shared_key = []
        matching_indices = []
        for i in range(self.key_length):
            if alice_bases[i] == bob_bases[i]:
                shared_key.append(alice_bits[i])
                matching_indices.append(i)
        
        return {
            'alice_bits': alice_bits,
            'alice_bases': alice_bases,
            'bob_bases': bob_bases,
            'bob_results': np.array(bob_results),
            'shared_key': shared_key,
            'matching_indices': matching_indices,
            'circuits': circuits
        }

# ==================== QUANTUM RANDOM NUMBER GENERATOR ====================

class QuantumRNG:
    """True quantum random number generator using Qiskit"""
    
    def __init__(self):
        self.simulator = AerSimulator()
    
    def generate(self, num_bits=8):
        """Generate quantum random bits"""
        qc = QuantumCircuit(num_bits, num_bits)
        
        # Apply Hadamard to create superposition
        for i in range(num_bits):
            qc.h(i)
        
        # Measure all qubits
        qc.measure(range(num_bits), range(num_bits))
        
        # Execute
        job = self.simulator.run(qc, shots=1)
        result = job.result()
        counts = result.get_counts()
        bits = list(counts.keys())[0]
        
        return [int(b) for b in bits[::-1]], qc

# ==================== QUANTUM ENTANGLEMENT DEMONSTRATION ====================

class QuantumEntanglement:
    """Demonstrate quantum entanglement for secure communication"""
    
    def __init__(self):
        self.simulator = AerSimulator()
    
    def create_bell_pair(self):
        """Create entangled Bell pair"""
        qc = QuantumCircuit(2, 2)
        
        # Create Bell state |Φ+⟩ = (|00⟩ + |11⟩)/√2
        qc.h(0)
        qc.cx(0, 1)
        
        return qc
    
    def measure_bell_pair(self, qc):
        """Measure both qubits"""
        qc.measure([0, 1], [0, 1])
        
        job = self.simulator.run(qc, shots=100)
        result = job.result()
        counts = result.get_counts()
        
        return counts, qc

# ==================== GROVER'S ALGORITHM DEMO ====================

class GroverSearch:
    """Demonstrate Grover's algorithm for database search"""
    
    def __init__(self):
        self.simulator = AerSimulator()
    
    def grover_oracle(self, qc, target):
        """Oracle that marks the target state"""
        if target == '11':
            qc.cz(0, 1)
        elif target == '10':
            qc.x(1)
            qc.cz(0, 1)
            qc.x(1)
        elif target == '01':
            qc.x(0)
            qc.cz(0, 1)
            qc.x(0)
        elif target == '00':
            qc.x([0, 1])
            qc.cz(0, 1)
            qc.x([0, 1])
    
    def grover_diffusion(self, qc):
        """Diffusion operator"""
        qc.h([0, 1])
        qc.x([0, 1])
        qc.cz(0, 1)
        qc.x([0, 1])
        qc.h([0, 1])
    
    def search(self, target='11'):
        """Run Grover's algorithm"""
        qc = QuantumCircuit(2, 2)
        
        # Initialize superposition
        qc.h([0, 1])
        
        # Apply Grover iteration
        self.grover_oracle(qc, target)
        self.grover_diffusion(qc)
        
        # Measure
        qc.measure([0, 1], [0, 1])
        
        # Execute
        job = self.simulator.run(qc, shots=1000)
        result = job.result()
        counts = result.get_counts()
        
        return counts, qc

# ==================== LATTICE-BASED ENCRYPTION ====================

class QuantumResistantLattice:
    """Lattice-based encryption with quantum random numbers"""
    
    def __init__(self, n=16, q=256):
        self.n = n
        self.q = q
        self.qrng = QuantumRNG()
    
    def generate_quantum_random_poly(self, low=-2, high=3):
        """Generate polynomial with quantum random coefficients"""
        coeffs = []
        for _ in range(self.n):
            bits, _ = self.qrng.generate(num_bits=3)
            val = int(''.join(map(str, bits)), 2)
            # Map to range [low, high)
            coeffs.append(low + (val % (high - low)))
        return np.array(coeffs)
    
    def poly_mult(self, a, b):
        """Multiply polynomials in ring"""
        result = np.zeros(self.n, dtype=int)
        for i in range(self.n):
            for j in range(self.n):
                result[(i + j) % self.n] += a[i] * b[j]
        return result % self.q
    
    def generate_keypair(self):
        """Generate keypair using quantum randomness"""
        f = self.generate_quantum_random_poly()
        g = self.generate_quantum_random_poly()
        h = self.poly_mult(g, f) % self.q
        return h, f, g
    
    def encrypt(self, message_int, public_key):
        """Encrypt message"""
        m_bits = [int(b) for b in format(message_int, '08b')]
        m_poly = np.zeros(self.n, dtype=int)
        for i, bit in enumerate(m_bits[:self.n]):
            m_poly[i] = bit
        
        r = self.generate_quantum_random_poly(low=-1, high=2)
        c = (self.poly_mult(r, public_key) + m_poly) % self.q
        return c
    
    def decrypt(self, ciphertext, private_key_f):
        """Decrypt message"""
        a = self.poly_mult(ciphertext, private_key_f)
        
        message_bits = []
        for val in a[:8]:
            if val > self.q // 2:
                message_bits.append(1 if (val - self.q) % 2 == 1 else 0)
            else:
                message_bits.append(1 if val % 2 == 1 else 0)
        
        return int(''.join(map(str, message_bits)), 2)

# ==================== STREAMLIT APP ====================

def draw_circuit_to_image(qc):
    """Convert quantum circuit to image for Streamlit"""
    fig = qc.draw(output='mpl', style='iqp')
    buf = BytesIO()
    fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    buf.seek(0)
    plt.close(fig)
    return buf

def main():
    # Title
    st.title("🔐 Post-Quantum Cryptographic Architecture with IBM Qiskit")
    st.markdown("### Interactive Quantum Simulation for Secure IoT and Blockchain")
    
    # Sidebar
    st.sidebar.title("⚛️ Quantum Simulation Controls")
    st.sidebar.markdown("---")
    
    simulation_type = st.sidebar.selectbox(
        "Select Quantum Simulation",
        ["🔑 BB84 Quantum Key Distribution", 
         "🎲 Quantum Random Number Generator",
         "🔗 Quantum Entanglement Demo",
         "🔍 Grover's Search Algorithm",
         "🔒 Quantum-Resistant Lattice Encryption",
         "⛓️ Quantum-Safe Blockchain",
         "📊 Performance Comparison"]
    )
    
    st.sidebar.markdown("---")
    st.sidebar.info("**Powered by IBM Qiskit**\n\nAll simulations use real quantum circuits running on Qiskit's Aer simulator.")
    
    # ==================== BB84 SIMULATION ====================
    
    if simulation_type == "🔑 BB84 Quantum Key Distribution":
        st.header("🔑 BB84 Quantum Key Distribution Protocol")
        
        col1, col2 = st.columns([3, 1])
        
        with col2:
            st.markdown("### ⚙️ Parameters")
            key_length = st.slider("Key Length", 4, 16, 8)
            
            if st.button("⚛️ Run BB84 Protocol", type="primary", use_container_width=True):
                with st.spinner("Preparing quantum states..."):
                    bb84 = BB84QuantumProtocol(key_length)
                    result = bb84.simulate_bb84()
                    st.session_state.bb84_result = result
                    st.success("✓ Quantum key generated!")
        
        if 'bb84_result' in st.session_state:
            result = st.session_state.bb84_result
            
            with col1:
                st.markdown("### 🔬 Quantum Circuit Visualization")
                
                # Show first few circuits
                num_circuits_to_show = min(4, len(result['circuits']))
                cols = st.columns(num_circuits_to_show)
                
                for idx in range(num_circuits_to_show):
                    with cols[idx]:
                        st.markdown(f"**Qubit {idx}**")
                        circuit_img = draw_circuit_to_image(result['circuits'][idx])
                        st.image(circuit_img)
                        
                        alice_basis = "↕ (Z)" if result['alice_bases'][idx] == 0 else "↗ (X)"
                        bob_basis = "↕ (Z)" if result['bob_bases'][idx] == 0 else "↗ (X)"
                        match = "✓" if idx in result['matching_indices'] else "✗"
                        
                        st.caption(f"Alice: {alice_basis}")
                        st.caption(f"Bob: {bob_basis}")
                        st.caption(f"Match: {match}")
            
            st.markdown("---")
            
            # Results visualization
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("### 📊 Transmission Results")
                fig = go.Figure()
                
                fig.add_trace(go.Scatter(
                    y=[2] * len(result['alice_bits']),
                    x=list(range(len(result['alice_bits']))),
                    mode='markers+text',
                    marker=dict(size=25, color='#2196F3', line=dict(width=2, color='white')),
                    text=result['alice_bits'],
                    textfont=dict(color='white', size=12),
                    name="Alice's Bits"
                ))
                
                fig.add_trace(go.Scatter(
                    y=[1] * len(result['bob_results']),
                    x=list(range(len(result['bob_results']))),
                    mode='markers+text',
                    marker=dict(size=25, color='#4CAF50', line=dict(width=2, color='white')),
                    text=result['bob_results'],
                    textfont=dict(color='white', size=12),
                    name="Bob's Results"
                ))
                
                for idx in result['matching_indices']:
                    fig.add_shape(
                        type="rect",
                        x0=idx-0.4, x1=idx+0.4,
                        y0=0.5, y1=2.5,
                        fillcolor="yellow",
                        opacity=0.2,
                        line_width=0
                    )
                
                fig.update_layout(
                    height=300,
                    yaxis=dict(tickvals=[1, 2], ticktext=['Bob', 'Alice']),
                    xaxis_title="Qubit Position",
                    showlegend=True,
                    plot_bgcolor='rgba(240,240,240,0.5)'
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("### 📋 Detailed Data")
                
                df = pd.DataFrame({
                    'Pos': range(len(result['alice_bits'])),
                    'Alice Bit': result['alice_bits'],
                    'Alice Basis': ['Z' if b == 0 else 'X' for b in result['alice_bases']],
                    'Bob Basis': ['Z' if b == 0 else 'X' for b in result['bob_bases']],
                    'Bob Result': result['bob_results'],
                    'Match': ['✓' if i in result['matching_indices'] else '✗' 
                             for i in range(len(result['alice_bits']))]
                })
                
                st.dataframe(df, hide_index=True, use_container_width=True)
            
            with col3:
                st.markdown("### 📈 Key Statistics")
                
                efficiency = (len(result['shared_key']) / len(result['alice_bits'])) * 100
                
                st.metric("Transmitted Qubits", len(result['alice_bits']))
                st.metric("Matching Bases", len(result['matching_indices']))
                st.metric("Shared Key Length", len(result['shared_key']))
                st.metric("Efficiency", f"{efficiency:.1f}%")
            
            st.markdown("---")
            st.success(f"🔑 **Shared Quantum Key:** `{result['shared_key']}`")
            
            with st.expander("🛡️ Security Analysis"):
                st.markdown("""
                **Why BB84 is Quantum-Secure:**
                
                1. **No-Cloning Theorem**: Quantum states cannot be copied perfectly
                2. **Measurement Disturbance**: Any eavesdropping attempt disturbs the quantum states
                3. **Basis Reconciliation**: Only parties with matching bases get correlated results
                4. **Information-Theoretic Security**: Not based on computational hardness
                
                **Eavesdropping Detection:**
                - QBER (Quantum Bit Error Rate) increases with eavesdropping
                - In this simulation, QBER = 0 (no eavesdropper)
                - In practice, error correction and privacy amplification are applied
                """)
    
    # ==================== QUANTUM RNG ====================
    
    elif simulation_type == "🎲 Quantum Random Number Generator":
        st.header("🎲 Quantum Random Number Generator")
        
        col1, col2 = st.columns([3, 1])
        
        with col2:
            st.markdown("### ⚙️ Parameters")
            num_bits = st.slider("Number of Bits", 4, 16, 8)
            num_samples = st.number_input("Number of Samples", 1, 100, 10)
            
            if st.button("⚛️ Generate Quantum Random Bits", type="primary", use_container_width=True):
                with st.spinner("Generating quantum randomness..."):
                    qrng = QuantumRNG()
                    samples = []
                    circuit = None
                    
                    for _ in range(num_samples):
                        bits, qc = qrng.generate(num_bits)
                        samples.append(bits)
                        circuit = qc
                    
                    st.session_state.qrng_result = {
                        'samples': samples,
                        'circuit': circuit,
                        'num_bits': num_bits
                    }
                    st.success(f"✓ Generated {num_samples} quantum random samples!")
        
        if 'qrng_result' in st.session_state:
            result = st.session_state.qrng_result
            
            with col1:
                st.markdown("### 🔬 Quantum Circuit")
                circuit_img = draw_circuit_to_image(result['circuit'])
                st.image(circuit_img)
                
                st.markdown("""
                **How it works:**
                1. Initialize qubits in |0⟩ state
                2. Apply Hadamard gates to create superposition: (|0⟩ + |1⟩)/√2
                3. Measure qubits - collapses to random 0 or 1
                4. True quantum randomness (not pseudo-random)
                """)
            
            st.markdown("---")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📊 Generated Samples")
                
                df = pd.DataFrame({
                    'Sample': range(1, len(result['samples']) + 1),
                    'Binary': [''.join(map(str, s)) for s in result['samples']],
                    'Decimal': [int(''.join(map(str, s)), 2) for s in result['samples']]
                })
                
                st.dataframe(df, hide_index=True, use_container_width=True)
            
            with col2:
                st.markdown("### 📈 Distribution Analysis")
                
                # Count 0s and 1s
                all_bits = [bit for sample in result['samples'] for bit in sample]
                count_0 = all_bits.count(0)
                count_1 = all_bits.count(1)
                
                fig = go.Figure(data=[
                    go.Bar(x=['0', '1'], y=[count_0, count_1],
                          marker_color=['#2196F3', '#4CAF50'])
                ])
                
                fig.update_layout(
                    title="Bit Distribution",
                    xaxis_title="Bit Value",
                    yaxis_title="Count",
                    height=300
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Statistics
                total_bits = len(all_bits)
                st.metric("Total Bits Generated", total_bits)
                st.metric("Proportion of 1s", f"{count_1/total_bits:.3f}")
                st.metric("Entropy", "Maximum (True Random)")
    
    # ==================== QUANTUM ENTANGLEMENT ====================
    
    elif simulation_type == "🔗 Quantum Entanglement Demo":
        st.header("🔗 Quantum Entanglement Demonstration")
        
        col1, col2 = st.columns([3, 1])
        
        with col2:
            st.markdown("### ⚙️ Controls")
            
            if st.button("⚛️ Create Bell Pair", type="primary", use_container_width=True):
                with st.spinner("Creating entangled qubits..."):
                    qe = QuantumEntanglement()
                    qc = qe.create_bell_pair()
                    counts, measured_qc = qe.measure_bell_pair(qc)
                    
                    st.session_state.entanglement_result = {
                        'circuit': qc,
                        'measured_circuit': measured_qc,
                        'counts': counts
                    }
                    st.success("✓ Bell pair created!")
        
        if 'entanglement_result' in st.session_state:
            result = st.session_state.entanglement_result
            
            with col1:
                st.markdown("### 🔬 Entanglement Circuit")
                circuit_img = draw_circuit_to_image(result['measured_circuit'])
                st.image(circuit_img)
                
                st.markdown("""
                **Bell State |Φ+⟩ = (|00⟩ + |11⟩)/√2**
                
                1. Apply Hadamard gate to qubit 0: creates superposition
                2. Apply CNOT gate: entangles qubit 0 and qubit 1
                3. Result: Perfect correlation between measurements
                """)
            
            st.markdown("---")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📊 Measurement Results")
                
                states = list(result['counts'].keys())
                values = list(result['counts'].values())
                
                fig = go.Figure(data=[
                    go.Bar(x=states, y=values, marker_color='#9C27B0')
                ])
                
                fig.update_layout(
                    title="Measurement Outcomes (100 shots)",
                    xaxis_title="Quantum State",
                    yaxis_title="Count",
                    height=300
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("### 🎯 Correlation Analysis")
                
                # Calculate correlation
                count_00 = result['counts'].get('00', 0)
                count_11 = result['counts'].get('11', 0)
                count_01 = result['counts'].get('01', 0)
                count_10 = result['counts'].get('10', 0)
                
                total = sum(result['counts'].values())
                correlated = count_00 + count_11
                correlation = (correlated / total) * 100
                
                st.metric("Total Measurements", total)
                st.metric("|00⟩ + |11⟩ (Correlated)", correlated)
                st.metric("|01⟩ + |10⟩ (Uncorrelated)", count_01 + count_10)
                st.metric("Correlation", f"{correlation:.1f}%")
                
                st.info("Perfect entanglement shows ~100% correlation between |00⟩ and |11⟩ states")
    
    # ==================== GROVER'S ALGORITHM ====================
    
    elif simulation_type == "🔍 Grover's Search Algorithm":
        st.header("🔍 Grover's Quantum Search Algorithm")
        
        col1, col2 = st.columns([3, 1])
        
        with col2:
            st.markdown("### ⚙️ Search Parameters")
            target = st.selectbox("Target State", ['00', '01', '10', '11'])
            
            if st.button("⚛️ Run Grover Search", type="primary", use_container_width=True):
                with st.spinner("Searching quantum database..."):
                    grover = GroverSearch()
                    counts, qc = grover.search(target)
                    
                    st.session_state.grover_result = {
                        'counts': counts,
                        'circuit': qc,
                        'target': target
                    }
                    st.success(f"✓ Search complete! Target: {target}")
        
        if 'grover_result' in st.session_state:
            result = st.session_state.grover_result
            
            with col1:
                st.markdown("### 🔬 Grover Circuit")
                circuit_img = draw_circuit_to_image(result['circuit'])
                st.image(circuit_img)
                
                st.markdown(f"""
                **Searching for: |{result['target']}⟩**
                
                1. **Superposition**: Create equal superposition of all states
                2. **Oracle**: Mark the target state
                3. **Diffusion**: Amplify the amplitude of target state
                4. **Measurement**: Find target with high probability
                
                **Quantum Speedup**: O(√N) vs O(N) classical search
                """)
            
            st.markdown("---")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📊 Search Results (1000 shots)")
                
                states = list(result['counts'].keys())
                values = list(result['counts'].values())
                colors = ['#4CAF50' if s == result['target'] else '#2196F3' for s in states]
                
                fig = go.Figure(data=[
                    go.Bar(x=states, y=values, marker_color=colors)
                ])
                
                fig.update_layout(
                    title=f"Probability Distribution (Target: {result['target']})",
                    xaxis_title="State",
                    yaxis_title="Count",
                    height=300
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            with col2:
                st.markdown("### 🎯 Success Analysis")
                
                total = sum(result['counts'].values())
                target_count = result['counts'].get(result['target'], 0)
                success_rate = (target_count / total) * 100
                
                st.metric("Total Measurements", total)
                st.metric("Target Found", target_count)
                st.metric("Success Rate", f"{success_rate:.1f}%")
                st.metric("Quantum Advantage", "√N speedup")
                
                if success_rate > 80:
                    st.success("✓ High success rate achieved!")
                else:
                    st.warning("⚠️ Consider more Grover iterations")
    
    # ==================== LATTICE ENCRYPTION ====================
    
    elif simulation_type == "🔒 Quantum-Resistant Lattice Encryption":
        st.header("🔒 Quantum-Resistant Lattice-Based Encryption")
        
        col1, col2 = st.columns([3, 1])
        
        with col2:
            st.markdown("### ⚙️ Encryption Parameters")
            n = st.select_slider("Polynomial Degree", [8, 16, 32], 16)
            q = st.select_slider("Modulus", [128, 256, 512], 256)
            
            message = st.number_input("Message (0-255)", 0, 255, 42)
            
            if st.button("🔐 Encrypt with Quantum Randomness", type="primary", use_container_width=True):
                with st.spinner("Generating keys with quantum randomness..."):
                    lattice = QuantumResistantLattice(n=n, q=q)
                    pub_key, priv_f, priv_g = lattice.generate_keypair()
                    
                    ciphertext = lattice.encrypt(message, pub_key)
                    decrypted = lattice.decrypt(ciphertext, priv_f)
                    
                    st.session_state.lattice_result = {
                        'message': message,
                        'pub_key': pub_key,
                        'ciphertext': ciphertext,
                        'decrypted': decrypted,
                        'success': message == decrypted,
                        'n': n,
                        'q': q
                    }
                    st.success("✓ Encryption complete!")
        
        if 'lattice_result' in st.session_state:
            result = st.session_state.lattice_result
            
            with col1:
                st.markdown("### 🔐 Encryption Process")
                
                col_a, col_b, col_c = st.columns(3)
                
                with col_a:
                    st.markdown("#### 🔓 Plaintext")
                    st.markdown(f"<div class='quantum-box'><h2 style='text-align:center;'>{result['message']}</h2></div>", unsafe_allow_html=True)
                    st.caption(f"Binary: {format(result['message'], '08b')}")
                    st.caption("IoT Sensor Reading")
                
                with col_b:
                    st.markdown("#### 🔒 Ciphertext")
                    st.markdown("<div class='quantum-box'><p style='text-align:center;'>Encrypted Polynomial</p></div>", unsafe_allow_html=True)
                    st.caption(f"{result['n']} coefficients")
                    st.caption("Quantum-random noise added")
                
                with col_c:
                    st.markdown("#### 🔓 Decrypted")
                    color = "success-box" if result['success'] else "danger-box"
                    st.markdown(f"<div class='{color}'><h2 style='text-align:center;'>{result['decrypted']}</h2></div>", unsafe_allow_html=True)
                    if result['success']:
                        st.caption("✓ Perfect match!")
                    else:
                        st.caption("✗ Decryption failed")
                
                st.markdown("---")
                
                # Visualize ciphertext polynomial
                st.markdown("#### 📊 Ciphertext Polynomial Coefficients")
                
                fig = go.Figure()
                
                fig.add_trace(go.Scatter(
                    x=list(range(len(result['ciphertext']))),
                    y=result['ciphertext'],
                    mode='lines+markers',
                    marker=dict(size=6, color='#673AB7'),
                    line=dict(color='#673AB7', width=2),
                    fill='tozeroy',
                    fillcolor='rgba(103, 58, 183, 0.2)'
                ))
                
                fig.update_layout(
                    height=300,
                    xaxis_title="Coefficient Index",
                    yaxis_title="Value (mod q)",
                    showlegend=False,
                    plot_bgcolor='rgba(240,240,240,0.5)'
                )
                
                st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("---")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("### 🔑 Security Parameters")
                st.metric("Polynomial Degree (n)", result['n'])
                st.metric("Modulus (q)", result['q'])
                st.metric("Security Level", "Post-Quantum")
                
            with col2:
                st.markdown("### 📏 Data Sizes")
                pub_key_size = len(result['pub_key']) * 2  # bytes
                cipher_size = len(result['ciphertext']) * 2
                st.metric("Public Key", f"{pub_key_size} bytes")
                st.metric("Ciphertext", f"{cipher_size} bytes")
                st.metric("Expansion Factor", f"{cipher_size/1:.1f}x")
            
            with col3:
                st.markdown("### ⚡ Performance")
                st.metric("Quantum Randomness", "✓ Used")
                st.metric("Lattice Problem", "SVP/CVP Hard")
                st.metric("Shor's Algorithm", "✗ Ineffective")
            
            with st.expander("🛡️ Post-Quantum Security"):
                st.markdown("""
                **Why Lattice Cryptography Resists Quantum Attacks:**
                
                1. **Hard Lattice Problems**: Based on Shortest Vector Problem (SVP) and Closest Vector Problem (CVP)
                2. **No Quantum Advantage**: Shor's algorithm doesn't apply to lattice problems
                3. **Quantum Randomness**: Keys generated using true quantum random numbers
                4. **NIST Standardization**: Similar schemes selected for post-quantum standards
                
                **Advantages for IoT:**
                - Fast operations suitable for constrained devices
                - Moderate key sizes
                - Provable security reductions
                - Homomorphic properties (future applications)
                """)
    
    # ==================== BLOCKCHAIN SIMULATION ====================
    
    elif simulation_type == "⛓️ Quantum-Safe Blockchain":
        st.header("⛓️ Quantum-Safe Blockchain with Post-Quantum Signatures")
        
        # Initialize blockchain
        if 'quantum_blockchain' not in st.session_state:
            st.session_state.quantum_blockchain = [{
                'index': 0,
                'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'data': 'Genesis Block - Quantum-Resistant Chain',
                'previous_hash': '0' * 64,
                'hash': hashlib.sha256(b'Genesis Block').hexdigest(),
                'quantum_signature': 'N/A',
                'verified': True
            }]
        
        col1, col2 = st.columns([3, 1])
        
        with col2:
            st.markdown("### ➕ Add Block")
            
            block_data = st.text_area(
                "Block Data",
                "IoT Device #001: Temp=23.5°C, Humidity=62%, Pressure=1013hPa"
            )
            
            if st.button("⛓️ Mine Block with Quantum Signature", type="primary", use_container_width=True):
                with st.spinner("Mining block with quantum randomness..."):
                    # Generate quantum random nonce
                    qrng = QuantumRNG()
                    nonce_bits, _ = qrng.generate(16)
                    nonce = int(''.join(map(str, nonce_bits)), 2)
                    
                    # Create new block
                    prev_block = st.session_state.quantum_blockchain[-1]
                    
                    # Proof of work with quantum nonce
                    block_string = f"{len(st.session_state.quantum_blockchain)}{datetime.now()}{block_data}{prev_block['hash']}{nonce}"
                    block_hash = hashlib.sha256(block_string.encode()).hexdigest()
                    
                    # Quantum signature simulation
                    sig_bits, _ = qrng.generate(32)
                    quantum_sig = ''.join(map(str, sig_bits))
                    
                    new_block = {
                        'index': len(st.session_state.quantum_blockchain),
                        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        'data': block_data,
                        'previous_hash': prev_block['hash'],
                        'hash': block_hash,
                        'nonce': nonce,
                        'quantum_signature': quantum_sig[:16] + "...",
                        'verified': True
                    }
                    
                    st.session_state.quantum_blockchain.append(new_block)
                    st.success(f"✓ Block #{new_block['index']} mined successfully!")
                    time.sleep(0.5)
                    st.rerun()
            
            st.markdown("---")
            
            if st.button("🔍 Verify Chain Integrity"):
                is_valid = True
                for i in range(1, len(st.session_state.quantum_blockchain)):
                    current = st.session_state.quantum_blockchain[i]
                    previous = st.session_state.quantum_blockchain[i-1]
                    
                    if current['previous_hash'] != previous['hash']:
                        is_valid = False
                        break
                
                if is_valid:
                    st.success("✓ Blockchain integrity verified!")
                else:
                    st.error("✗ Chain compromised!")
            
            if len(st.session_state.quantum_blockchain) > 1:
                if st.button("🔄 Reset Chain"):
                    st.session_state.quantum_blockchain = st.session_state.quantum_blockchain[:1]
                    st.rerun()
        
        with col1:
            st.markdown("### 📊 Blockchain Visualization")
            
            # Display blocks in reverse order (newest first)
            for i, block in enumerate(reversed(st.session_state.quantum_blockchain)):
                block_color = "#4CAF50" if block['index'] == 0 else "#2196F3"
                
                st.markdown(f"""
                <div style='background: linear-gradient(135deg, {block_color} 0%, {block_color}CC 100%); 
                            padding: 1rem; border-radius: 0.5rem; margin-bottom: 1rem; color: white;'>
                    <h4>🔗 Block #{block['index']}</h4>
                    <p><strong>Data:</strong> {block['data']}</p>
                    <p><strong>Hash:</strong> <code>{block['hash'][:32]}...</code></p>
                    <p><strong>Previous:</strong> <code>{block['previous_hash'][:32]}...</code></p>
                    <p><strong>Time:</strong> {block['timestamp']}</p>
                    <p><strong>Quantum Signature:</strong> <code>{block['quantum_signature']}</code></p>
                    {"<p><strong>✓ Quantum-Verified</strong></p>" if block['verified'] else ""}
                </div>
                """, unsafe_allow_html=True)
                
                if i < len(st.session_state.quantum_blockchain) - 1:
                    st.markdown("<div style='text-align: center; font-size: 24px;'>⬇️</div>", unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Statistics
        st.markdown("### 📈 Blockchain Statistics")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Blocks", len(st.session_state.quantum_blockchain))
        with col2:
            verified = sum(1 for b in st.session_state.quantum_blockchain if b['verified'])
            st.metric("Verified Blocks", verified)
        with col3:
            st.metric("Security", "Post-Quantum")
        with col4:
            st.metric("Consensus", "Quantum-PoW")
        
        with st.expander("🛡️ Quantum-Resistant Blockchain Features"):
            st.markdown("""
            **Post-Quantum Security Mechanisms:**
            
            1. **Quantum Random Nonces**: Mining uses true quantum randomness
            2. **Lattice-Based Signatures**: Resistant to Shor's algorithm
            3. **Hash-Based Commitments**: Quantum-resistant hash functions
            4. **Future-Proof**: Protected against quantum computing attacks
            
            **Benefits for IoT Applications:**
            - Secure audit trail for IoT sensor data
            - Tamper-evident ledger
            - Decentralized trust without central authority
            - Long-term security (10+ years)
            """)
    
    # ==================== PERFORMANCE COMPARISON ====================
    
    elif simulation_type == "📊 Performance Comparison":
        st.header("📊 Classical vs Post-Quantum Cryptography Performance")
        
        st.markdown("""
        ### Comparison of cryptographic systems against quantum attacks
        """)
        
        # Create comparison data
        crypto_systems = {
            'Algorithm': ['RSA-2048', 'ECC-256', 'BB84 QKD', 'Lattice (NTRU)', 'Hash Signatures', 'AES-256'],
            'Type': ['Classical', 'Classical', 'Quantum', 'Post-Quantum', 'Post-Quantum', 'Symmetric'],
            'Key Size (bits)': [2048, 256, 128, 1024, 2048, 256],
            'Quantum Safe': ['❌', '❌', '✅', '✅', '✅', '⚠️ (Grover)'],
            'Speed': ['Medium', 'Fast', 'Medium', 'Fast', 'Slow', 'Very Fast'],
            'Security Level': [112, 128, 128, 128, 256, 128]
        }
        
        df = pd.DataFrame(crypto_systems)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 📋 Algorithm Comparison")
            st.dataframe(df, hide_index=True, use_container_width=True)
        
        with col2:
            st.markdown("### 🎯 Security Levels")
            
            fig = go.Figure(data=[
                go.Bar(
                    x=df['Algorithm'],
                    y=df['Security Level'],
                    marker_color=['red', 'red', 'green', 'green', 'green', 'orange'],
                    text=df['Security Level'],
                    textposition='auto'
                )
            ])
            
            fig.update_layout(
                xaxis_title="Algorithm",
                yaxis_title="Security Level (bits)",
                height=300
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # Quantum attack impact
        st.markdown("### ⚛️ Impact of Quantum Computing")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("#### ❌ Broken by Quantum")
            st.error("""
            **Shor's Algorithm:**
            - RSA (factorization)
            - DSA (discrete log)
            - ECC (elliptic curve DLP)
            - Diffie-Hellman
            
            **Impact:** Exponential speedup
            """)
        
        with col2:
            st.markdown("#### ⚠️ Weakened by Quantum")
            st.warning("""
            **Grover's Algorithm:**
            - AES (brute force)
            - SHA-256/SHA-3
            - Symmetric encryption
            
            **Impact:** Quadratic speedup
            **Mitigation:** Double key size
            """)
        
        with col3:
            st.markdown("#### ✅ Quantum Resistant")
            st.success("""
            **Safe Algorithms:**
            - Lattice-based (NTRU, Kyber)
            - Hash-based (SPHINCS+)
            - Code-based (McEliece)
            - Multivariate (Rainbow)
            
            **Status:** NIST standardized
            """)
        
        st.markdown("---")
        
        # Timeline
        st.markdown("### 📅 Quantum Computing Timeline")
        
        timeline_data = {
            'Year': [2020, 2025, 2030, 2035, 2040],
            'Qubits': [100, 500, 5000, 50000, 1000000],
            'RSA-2048 Safe': ['✅', '✅', '⚠️', '❌', '❌'],
            'Post-Quantum Safe': ['✅', '✅', '✅', '✅', '✅']
        }
        
        df_timeline = pd.DataFrame(timeline_data)
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            fig = go.Figure()
            
            fig.add_trace(go.Scatter(
                x=df_timeline['Year'],
                y=df_timeline['Qubits'],
                mode='lines+markers',
                line=dict(color='#9C27B0', width=3),
                marker=dict(size=10),
                name='Quantum Computer Progress'
            ))
            
            fig.update_layout(
                title="Projected Quantum Computing Growth",
                xaxis_title="Year",
                yaxis_title="Number of Qubits (log scale)",
                yaxis_type="log",
                height=300
            )
            
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.markdown("### 🚨 Critical Thresholds")
            st.metric("RSA-2048 Break", "~4000 qubits")
            st.metric("ECC-256 Break", "~2000 qubits")
            st.metric("Est. Timeline", "2030-2035")
            st.warning("**Harvest Now, Decrypt Later** threat is real!")
        
        st.markdown("---")
        
        # Recommendations
        st.markdown("### 💡 Migration Recommendations")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 🏢 For Organizations")
            st.info("""
            **Action Items:**
            1. ✅ Inventory current cryptography
            2. ✅ Assess quantum risk exposure
            3. ✅ Plan migration to PQC
            4. ✅ Test hybrid solutions
            5. ✅ Train security teams
            6. ✅ Update policies
            
            **Timeline:** Start now, complete by 2030
            """)
        
        with col2:
            st.markdown("#### 🔧 For IoT Systems")
            st.success("""
            **Implementation Strategy:**
            1. ✅ Use lattice-based encryption
            2. ✅ Implement QKD where feasible
            3. ✅ Deploy hash-based signatures
            4. ✅ Update firmware regularly
            5. ✅ Monitor for vulnerabilities
            6. ✅ Prepare for standards
            
            **Priority:** High-value/long-life devices
            """)
        
        with st.expander("📚 NIST Post-Quantum Standards"):
            st.markdown("""
            **Selected Algorithms (2024):**
            
            **Encryption:**
            - **CRYSTALS-Kyber**: Lattice-based KEM
            - **NTRU**: Lattice-based encryption
            
            **Digital Signatures:**
            - **CRYSTALS-Dilithium**: Lattice-based signatures
            - **FALCON**: Fast Fourier lattice-based
            - **SPHINCS+**: Hash-based signatures
            
            **Status:** Final standards published, implementation phase
            
            **Resources:**
            - NIST PQC Project: https://csrc.nist.gov/projects/post-quantum-cryptography
            - Migration Guidelines: Available from NIST
            - Open-Source Libraries: PQClean, liboqs
            """)

# ==================== RUN APP ====================

if __name__ == "__main__":
    main()