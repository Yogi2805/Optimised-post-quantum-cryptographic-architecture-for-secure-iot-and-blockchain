import React, { useState, useEffect } from 'react';
import axios from 'axios';
import {
  ResponsiveContainer, BarChart, Bar, XAxis, YAxis,
  CartesianGrid, Tooltip, Legend, Cell, LineChart, Line
} from 'recharts';
import MetricCard from '../components/MetricCard';
import { API_BASE_URL } from '../config/api';

const API = API_BASE_URL;

export default function PerformancePage() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchData();
  }, []);

  async function fetchData() {
    setLoading(true);
    try {
      const { data } = await axios.get(`${API}/performance`);
      setData(data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  }

  if (!data) return <div className="card skeleton" style={{ height: 400 }}></div>;

  return (
    <div>
      <div className="page-header">
        <h2>📊 Performance & NIST Standards</h2>
        <p>Comparative analysis of Classical (RSA/ECC) vs Post-Quantum (Lattice/Hash) cryptographic
          algorithms and the current status of global standardization.</p>
      </div>

      <div className="metrics-grid">
        <MetricCard label="PQ Standards" value="4 Selected" icon="📋" variant="info" />
        <MetricCard label="Quantum Risk" value="High (2030+)" icon="🚨" variant="danger" />
        <MetricCard label="Recommended" value="Kyber/Dilithium" icon="💎" variant="green" />
        <MetricCard label="Security Level" value="128/256 Bit" icon="🛡️" />
      </div>

      <div className="grid-2">
        {/* Key Sizes */}
        <div className="card">
          <div className="card-header"><span className="card-title">📏 Key Size Comparison (Bits)</span></div>
          <div className="card-body">
            <ResponsiveContainer width="100%" height={260}>
              <BarChart data={data.algorithms} layout="vertical" margin={{ left: 30 }}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" horizontal={false} />
                <XAxis type="number" tick={{ fill: '#8B9CC8', fontSize: 11 }} />
                <YAxis dataKey="name" type="category" tick={{ fill: '#8B9CC8', fontSize: 11 }} />
                <Tooltip
                  contentStyle={{ background: '#0A1628', border: '1px solid rgba(123,47,190,0.4)', borderRadius: 8 }}
                />
                <Bar dataKey="key_size_bits" name="Key Size (Bits)" radius={[0, 4, 4, 0]}>
                  {data.algorithms.map((entry, index) => (
                    <Cell key={index} fill={entry.type === 'Classical' ? '#FF2D78' : '#7B2FBE'} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
            <div style={{ textAlign: 'center', fontSize: '0.7rem', color: 'var(--text-muted)' }}>
              <span style={{ color: '#FF2D78' }}>■ Classical</span> <span style={{ marginLeft: 15, color: '#7B2FBE' }}>■ Post-Quantum</span>
            </div>
          </div>
        </div>

        {/* Timeline */}
        <div className="card">
          <div className="card-header"><span className="card-title">📅 Quantum Computing Progress</span></div>
          <div className="card-body">
            <ResponsiveContainer width="100%" height={260}>
              <LineChart data={data.timeline}>
                <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
                <XAxis dataKey="year" tick={{ fill: '#8B9CC8', fontSize: 11 }} />
                <YAxis scale="log" domain={['auto', 'auto']} tick={{ fill: '#8B9CC8', fontSize: 11 }} />
                <Tooltip
                  contentStyle={{ background: '#0A1628', border: '1px solid rgba(123,47,190,0.4)', borderRadius: 8 }}
                />
                <Legend />
                <Line type="monotone" dataKey="qubits" name="Est. Qubits" stroke="#00E5FF" strokeWidth={3} dot={{ fill: '#00E5FF', r: 5 }} />
              </LineChart>
            </ResponsiveContainer>
            <div className="alert alert-warning" style={{ fontSize: '0.75rem', marginTop: 10, padding: 8 }}>
              ⚠ <strong>Critical:</strong> RSA-2048 is estimated to be broken at ~4,000 stable qubits (approx. 2030-2035).
            </div>
          </div>
        </div>
      </div>

      <div className="divider" />

      <div className="grid-sidebar" style={{ gridTemplateColumns: '1fr 300px' }}>
        {/* NIST Standards Table */}
        <div className="card">
          <div className="card-header"><span className="card-title">📜 NIST PQC Standards (2024 Finalist)</span></div>
          <div className="card-body" style={{ padding: 0 }}>
            <div className="table-wrapper">
              <table>
                <thead>
                  <tr>
                    <th>Algorithm</th>
                    <th>Purpose</th>
                    <th>Mathematical Basis</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  {data.nist_standards.map((std, i) => (
                    <tr key={i}>
                      <td style={{ fontWeight: 700, color: 'var(--accent-cyan)' }}>{std.name}</td>
                      <td style={{ fontSize: '0.85rem' }}>{std.purpose}</td>
                      <td style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>{std.basis}</td>
                      <td><span className="badge badge-success">{std.status}</span></td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>

        {/* Threat Matrix */}
        <div className="card">
          <div className="card-header"><span className="card-title">☣️ Threat Matrix</span></div>
          <div className="card-body">
            <div style={{ display: 'flex', flexDirection: 'column', gap: 16 }}>
              <div>
                <div className="form-label" style={{ color: 'var(--accent-pink)' }}>Shor's Algorithm</div>
                <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)', marginBottom: 5 }}>
                  Breaks asymmetric crypto via period finding.
                </div>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 5 }}>
                  {data.threat_matrix.shors_algorithm.map(a => (
                    <span key={a} className="badge badge-danger" style={{ fontSize: '0.6rem' }}>{a}</span>
                  ))}
                </div>
              </div>
              <div>
                <div className="form-label" style={{ color: 'var(--accent-orange)' }}>Grover's Algorithm</div>
                <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)', marginBottom: 5 }}>
                  Quadratically speeds up brute force.
                </div>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 5 }}>
                  {data.threat_matrix.grovers_algorithm.map(a => (
                    <span key={a} className="badge badge-warning" style={{ fontSize: '0.6rem' }}>{a}</span>
                  ))}
                </div>
              </div>
              <div>
                <div className="form-label" style={{ color: 'var(--accent-green)' }}>Post-Quantum Safe</div>
                <div style={{ fontSize: '0.75rem', color: 'var(--text-secondary)', marginBottom: 5 }}>
                  Resistant to known quantum attacks.
                </div>
                <div style={{ display: 'flex', flexWrap: 'wrap', gap: 5 }}>
                  {data.threat_matrix.quantum_safe.map(a => (
                    <span key={a} className="badge badge-success" style={{ fontSize: '0.6rem' }}>{a}</span>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
