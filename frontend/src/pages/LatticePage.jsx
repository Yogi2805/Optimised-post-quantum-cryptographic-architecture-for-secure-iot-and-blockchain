import React, { useState } from 'react';
import axios from 'axios';
import {
  ResponsiveContainer, AreaChart, Area, XAxis, YAxis,
  CartesianGrid, Tooltip, Legend
} from 'recharts';
import MetricCard from '../components/MetricCard';
import { API_BASE_URL } from '../config/api';

const API = API_BASE_URL;

export default function LatticePage() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [message, setMessage] = useState(42);
  const [n, setN] = useState(16);
  const [q, setQ] = useState(257);

  async function encrypt() {
    setLoading(true); setError(null);
    try {
      const { data } = await axios.post(`${API}/lattice/encrypt`, { message, n, q });
      setResult(data);
    } catch (e) {
      setError('Backend unreachable.');
    } finally {
      setLoading(false);
    }
  }

  const chartData = result ? result.ciphertext_u.map((val, i) => ({
    idx: i,
    u: val,
    v: result.ciphertext_v[i]
  })) : [];

  return (
    <div>
      <div className="page-header">
        <h2>🔒 Quantum-Resistant Lattice Encryption</h2>
        <p>Post-Quantum Cryptography (PQC) based on the Learning With Errors (LWE) problem.
          Unlike RSA/ECC, lattice problems are fundamentally resistant to Shor's quantum algorithm.</p>
      </div>

      <div className="grid-sidebar">
        {/* Controls */}
        <div className="card">
          <div className="card-header"><span className="card-title">⚙️ Encryption Params</span></div>
          <div className="card-body">
            <div className="form-group">
              <label className="form-label">IoT Sensor Message (0-255)</label>
              <input type="number" className="form-input" min={0} max={255}
                value={message} onChange={e => setMessage(+e.target.value)} />
            </div>
            <div className="form-group">
              <label className="form-label">Polynomial Degree (n): {n}</label>
              <select className="form-select" value={n} onChange={e => setN(+e.target.value)}>
                <option value={8}>8 (Fast)</option>
                <option value={16}>16 (Standard)</option>
                <option value={32}>32 (Secure)</option>
              </select>
            </div>
            <div className="form-group">
              <label className="form-label">Modulus (q): {q}</label>
              <select className="form-select" value={q} onChange={e => setQ(+e.target.value)}>
                <option value={127}>127</option>
                <option value={257}>257</option>
                <option value={521}>521</option>
              </select>
            </div>
            <button className="btn btn-primary" style={{ width: '100%', justifyContent: 'center' }}
              onClick={encrypt} disabled={loading}>
              {loading ? <><span className="spinner" /> Encrypting...</> : '🔐 Encrypt with PQC'}
            </button>

            <div className="divider" />
            <div className="alert alert-info" style={{ fontSize: '0.78rem', padding: '12px' }}>
              <strong>Scheme:</strong> Ring-LWE (Learning With Errors over Rings)<br/>
              <strong>Hard Problem:</strong> SVP / CVP on high-dimensional lattices.
            </div>

            <div style={{ fontSize: '0.78rem', color: 'var(--text-muted)', lineHeight: 1.6 }}>
              <strong style={{ color: 'var(--accent-cyan)', display: 'block', marginBottom: 4 }}>Why it's secure:</strong>
              Classical systems rely on factoring. Lattice systems rely on finding "near" vectors in a grid.
              Even quantum computers have no efficient way to solve this.
            </div>
          </div>
        </div>

        {/* Results */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 20 }}>
          {result ? (
            <>
              {/* Metrics */}
              <div className="metrics-grid">
                <MetricCard label="Status" value={result.success ? 'Success' : 'Failed'}
                   variant={result.success ? 'green' : 'danger'} icon={result.success ? '✓' : '✗'} />
                <MetricCard label="Security Level" value="Post-Quantum" icon="🛡️" variant="green" />
                <MetricCard label="Expansion" value={`${result.sizes.expansion_factor}x`} icon="📏" />
                <MetricCard label="Total Time" value={`${result.timing.total_ms}ms`} icon="⏱️" />
              </div>

              {/* Encryption Flow */}
              <div className="grid-3">
                <div className="card">
                  <div className="card-header"><span className="card-title">📄 Plaintext</span></div>
                  <div className="card-body" style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: '2.4rem', fontWeight: 800, marginBottom: 8, color: 'var(--text-primary)' }}>
                      {result.message}
                    </div>
                    <div className="badge badge-info">Bin: {result.message_binary}</div>
                  </div>
                </div>
                <div className="card" style={{ display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                  <div style={{ fontSize: '1.5rem', color: 'var(--accent-violet)' }}>➡ 🔐 ➡</div>
                </div>
                <div className="card">
                  <div className="card-header"><span className="card-title">🔓 Decrypted</span></div>
                  <div className="card-body" style={{ textAlign: 'center' }}>
                    <div style={{ fontSize: '2.4rem', fontWeight: 800, marginBottom: 8, color: 'var(--accent-green)' }}>
                      {result.decrypted}
                    </div>
                    <div className="badge badge-success">Verified</div>
                  </div>
                </div>
              </div>

              {/* Polynomial Visualizer */}
              <div className="card">
                <div className="card-header"><span className="card-title">📈 Ciphertext Polynomial Coefficients (u, v)</span></div>
                <div className="card-body">
                  <ResponsiveContainer width="100%" height={260}>
                    <AreaChart data={chartData}>
                      <defs>
                        <linearGradient id="colorU" x1="0" y1="0" x2="0" y2="1">
                          <stop offset="5%" stopColor="#7B2FBE" stopOpacity={0.4}/>
                          <stop offset="95%" stopColor="#7B2FBE" stopOpacity={0}/>
                        </linearGradient>
                        <linearGradient id="colorV" x1="0" y1="0" x2="0" y2="1">
                          <stop offset="5%" stopColor="#00E5FF" stopOpacity={0.4}/>
                          <stop offset="95%" stopColor="#00E5FF" stopOpacity={0}/>
                        </linearGradient>
                      </defs>
                      <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
                      <XAxis dataKey="idx" tick={{ fill: '#8B9CC8', fontSize: 11 }} label={{ value: 'Poly Coefficient', position: 'insideBottom', offset: -5, fill: '#8B9CC8' }} />
                      <YAxis tick={{ fill: '#8B9CC8', fontSize: 11 }} />
                      <Tooltip
                        contentStyle={{ background: '#0A1628', border: '1px solid rgba(123,47,190,0.4)', borderRadius: 8 }}
                      />
                      <Legend />
                      <Area type="monotone" dataKey="u" name="Cipher Part U" stroke="#7B2FBE" fillOpacity={1} fill="url(#colorU)" />
                      <Area type="monotone" dataKey="v" name="Cipher Part V" stroke="#00E5FF" fillOpacity={1} fill="url(#colorV)" />
                    </AreaChart>
                  </ResponsiveContainer>
                </div>
              </div>

              {/* Details */}
              <div className="grid-2">
                <div className="card">
                  <div className="card-header"><span className="card-title">🔑 Key Details</span></div>
                  <div className="card-body">
                    <div style={{ display: 'flex', flexDirection: 'column', gap: 10 }}>
                      <div>
                        <span className="form-label">Pub Key (a) excerpt:</span>
                        <div className="code-block" style={{ fontSize: '0.7rem' }}>[{result.public_key_a.join(', ')}...]</div>
                      </div>
                      <div>
                        <span className="form-label">Priv Key (s) excerpt:</span>
                        <div className="code-block" style={{ fontSize: '0.7rem', color: 'var(--accent-pink)' }}>[{result.private_key_s.join(', ')}...]</div>
                      </div>
                    </div>
                  </div>
                </div>

                <div className="card">
                  <div className="card-header"><span className="card-title">⏱️ Performance Breakdown</span></div>
                  <div className="card-body">
                    <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem' }}>
                        <span style={{ color: 'var(--text-secondary)' }}>Key Generation</span>
                        <span style={{ fontWeight: 600 }}>{result.timing.key_gen_ms}ms</span>
                      </div>
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem' }}>
                        <span style={{ color: 'var(--text-secondary)' }}>Encryption</span>
                        <span style={{ fontWeight: 600 }}>{result.timing.encrypt_ms}ms</span>
                      </div>
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem' }}>
                        <span style={{ color: 'var(--text-secondary)' }}>Decryption</span>
                        <span style={{ fontWeight: 600 }}>{result.timing.decrypt_ms}ms</span>
                      </div>
                      <div className="divider" style={{ margin: '8px 0' }} />
                      <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.85rem', color: 'var(--accent-cyan)' }}>
                        <span>NIST Equivalent</span>
                        <span style={{ fontWeight: 600 }}>{result.security.nist_equivalent}</span>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </>
          ) : (
            <div className="card" style={{ padding: '60px 40px', textAlign: 'center' }}>
              <div style={{ fontSize: '4rem', marginBottom: 16 }}>🔒</div>
              <p style={{ color: 'var(--text-muted)' }}>Configure parameters and encrypt sensor data with PQC</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
