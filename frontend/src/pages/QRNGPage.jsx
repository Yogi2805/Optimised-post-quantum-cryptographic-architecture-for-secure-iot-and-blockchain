import React, { useState } from 'react';
import axios from 'axios';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis,
  CartesianGrid, Tooltip, Cell
} from 'recharts';
import MetricCard from '../components/MetricCard';
import { API_BASE_URL } from '../config/api';

const API = API_BASE_URL;

export default function QRNGPage() {
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [numBits, setNumBits] = useState(8);
  const [numSamples, setNumSamples] = useState(20);

  async function generate() {
    setLoading(true);
    setError(null);
    try {
      const { data } = await axios.post(`${API}/qrng`, { num_bits: numBits, num_samples: numSamples });
      setResult(data);
    } catch (e) {
      setError('Backend unreachable. Make sure Flask is running.');
    } finally {
      setLoading(false);
    }
  }

  const distributionData = result ? [
    { name: 'Zeros', value: result.distribution.zeros, color: '#7B2FBE' },
    { name: 'Ones', value: result.distribution.ones, color: '#00E5FF' }
  ] : [];

  return (
    <div>
      <div className="page-header">
        <h2>🎲 Quantum Random Number Generator</h2>
        <p>Generate true random bits by simulating the collapse of a quantum superposition.
          Unlike pseudo-random generators, QRNG is fundamentally unpredictable.</p>
      </div>

      <div className="grid-sidebar">
        {/* Controls */}
        <div className="card">
          <div className="card-header"><span className="card-title">⚙️ Generation Config</span></div>
          <div className="card-body">
            <div className="form-group">
              <label className="form-label">Bits per Sample: {numBits}</label>
              <input type="range" className="form-range" min={4} max={16} step={1}
                value={numBits} onChange={e => setNumBits(+e.target.value)} />
            </div>
            <div className="form-group">
              <label className="form-label">Number of Samples: {numSamples}</label>
              <input type="range" className="form-range" min={5} max={100} step={5}
                value={numSamples} onChange={e => setNumSamples(+e.target.value)} />
            </div>
            <button className="btn btn-primary" style={{ width: '100%', justifyContent: 'center' }}
              onClick={generate} disabled={loading}>
              {loading ? <><span className="spinner" /> Generating...</> : '⚛️ Generate Quantum Bits'}
            </button>
            {error && <div className="alert alert-danger" style={{ marginTop: 12 }}>{error}</div>}

            <div className="divider" />
            <div style={{ fontSize: '0.8rem', color: 'var(--text-muted)', lineHeight: 1.6 }}>
              <strong style={{ color: 'var(--accent-cyan)', display: 'block', marginBottom: 4 }}>The Process:</strong>
              1. Initialize {numBits} qubits in |0⟩ state<br/>
              2. Apply Hadamard gates (H) to all<br/>
              3. Measurement collapses superposition<br/>
              4. Results in {numBits} random bits
            </div>
          </div>
        </div>

        {/* Results */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 20 }}>
          {result ? (
            <>
              {/* Metrics */}
              <div className="metrics-grid">
                <MetricCard label="Total Bits" value={result.distribution.total} icon="🔢" />
                <MetricCard label="Entropy Quality" value={result.entropy_quality}
                  variant={result.entropy_quality === 'EXCELLENT' ? 'green' : 'default'} icon="✨" />
                <MetricCard label="Proportion of 1s" value={result.proportion_ones} icon="📈" />
                <MetricCard label="Time" value={`${result.elapsed_ms}ms`} icon="⏱️" />
              </div>

              <div className="grid-2">
                {/* Chart */}
                <div className="card">
                  <div className="card-header"><span className="card-title">📊 Bit Distribution</span></div>
                  <div className="card-body">
                    <ResponsiveContainer width="100%" height={200}>
                      <BarChart data={distributionData} layout="vertical" margin={{ left: -20 }}>
                        <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" horizontal={false} />
                        <XAxis type="number" hide />
                        <YAxis dataKey="name" type="category" tick={{ fill: '#8B9CC8', fontSize: 12 }} />
                        <Tooltip
                          contentStyle={{ background: '#0A1628', border: '1px solid rgba(123,47,190,0.4)', borderRadius: 8 }}
                          cursor={{ fill: 'transparent' }}
                        />
                        <Bar dataKey="value" radius={[0, 4, 4, 0]} barSize={30}>
                          {distributionData.map((entry, index) => (
                            <Cell key={`cell-${index}`} fill={entry.color} />
                          ))}
                        </Bar>
                      </BarChart>
                    </ResponsiveContainer>
                    <div style={{ textAlign: 'center', marginTop: 10 }}>
                      <span className="badge badge-info">Chi-Square: {result.chi_square}</span>
                    </div>
                  </div>
                </div>

                {/* Samples Table */}
                <div className="card">
                  <div className="card-header"><span className="card-title">📋 Sample Output (First 8)</span></div>
                  <div className="card-body" style={{ padding: 0 }}>
                    <div className="table-wrapper">
                      <table>
                        <thead>
                          <tr>
                            <th>#</th>
                            <th>Binary Stream</th>
                            <th>Dec</th>
                          </tr>
                        </thead>
                        <tbody>
                          {result.samples.slice(0, 8).map((s, i) => (
                            <tr key={i}>
                              <td style={{ color: 'var(--text-muted)' }}>{i+1}</td>
                              <td style={{ fontFamily: 'var(--font-mono)', fontSize: '0.75rem', letterSpacing: '0.1em' }}>
                                {s.binary}
                              </td>
                              <td style={{ fontWeight: 600, color: 'var(--accent-cyan)' }}>{s.decimal}</td>
                            </tr>
                          ))}
                        </tbody>
                      </table>
                    </div>
                  </div>
                </div>
              </div>

              {/* Bit Stream Visualization */}
              <div className="card">
                <div className="card-header"><span className="card-title">🧬 Generated Bit Stream</span></div>
                <div className="card-body">
                  <div style={{
                    display: 'flex', flexWrap: 'wrap', gap: 4,
                    maxHeight: 120, overflowY: 'auto', padding: 10,
                    background: 'rgba(0,0,0,0.2)', borderRadius: 8
                  }}>
                    {result.samples.flatMap(s => s.binary.split('')).map((bit, i) => (
                      <span key={i} style={{
                        width: 14, height: 14, display: 'flex', alignItems: 'center', justifyContent: 'center',
                        fontSize: '0.65rem', borderRadius: 2,
                        background: bit === '1' ? 'rgba(0,229,255,0.2)' : 'rgba(123,47,190,0.15)',
                        color: bit === '1' ? 'var(--accent-cyan)' : 'var(--accent-violet)',
                        border: `1px solid ${bit === '1' ? 'rgba(0,229,255,0.3)' : 'rgba(123,47,190,0.3)'}`
                      }}>
                        {bit}
                      </span>
                    ))}
                  </div>
                </div>
              </div>
            </>
          ) : (
            <div className="card" style={{ padding: '60px 40px', textAlign: 'center' }}>
              <div style={{ fontSize: '4rem', marginBottom: 16 }}>🎲</div>
              <p style={{ color: 'var(--text-muted)' }}>Set bits and samples to generate quantum randomness</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
