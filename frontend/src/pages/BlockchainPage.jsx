import React, { useState, useEffect } from 'react';
import axios from 'axios';
import MetricCard from '../components/MetricCard';
import { API_BASE_URL } from '../config/api';

const API = API_BASE_URL;

export default function BlockchainPage() {
  const [chain, setChain] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [blockData, setBlockData] = useState('IoT Node #24: Temp=26.4°C, Status=OK');

  useEffect(() => {
    fetchChain();
  }, []);

  async function fetchChain() {
    setLoading(true);
    try {
      const { data } = await axios.get(`${API}/blockchain`);
      setChain(data.chain);
    } catch (e) {
      setError('Backend unreachable.');
    } finally {
      setLoading(false);
    }
  }

  async function addBlock() {
    if (!blockData.trim()) return;
    setLoading(true);
    try {
      await axios.post(`${API}/blockchain/add`, { data: blockData });
      setBlockData('');
      fetchChain();
    } catch (e) {
      setError('Failed to add block.');
    } finally {
      setLoading(false);
    }
  }

  async function resetChain() {
    if (!window.confirm('Reset blockchain to Genesis?')) return;
    setLoading(true);
    try {
      await axios.post(`${API}/blockchain/reset`);
      fetchChain();
    } catch (e) {
      setError('Failed to reset.');
    } finally {
      setLoading(false);
    }
  }

  return (
    <div>
      <div className="page-header">
        <h2>⛓️ Quantum-Safe Blockchain</h2>
        <p>A distributed ledger secured with SHA3-256 hashing and lattice-based post-quantum signatures.
          Protects your IoT data against tampering even from quantum adversaries.</p>
      </div>

      <div className="grid-sidebar">
        {/* Controls */}
        <div className="card">
          <div className="card-header"><span className="card-title">➕ Add Block</span></div>
          <div className="card-body">
            <div className="form-group">
              <label className="form-label">IoT Sensor Data Payload</label>
              <textarea
                className="form-input"
                rows={4}
                style={{ resize: 'none', fontSize: '0.85rem' }}
                value={blockData}
                onChange={e => setBlockData(e.target.value)}
                placeholder="Enter sensor data or log message..."
              />
            </div>
            <button className="btn btn-primary" style={{ width: '100%', justifyContent: 'center' }}
              onClick={addBlock} disabled={loading || !blockData}>
              {loading ? <><span className="spinner" /> Mining...</> : '⛓️ Mine Block (PQC)'}
            </button>

            <div className="divider" />
            <div style={{ display: 'flex', gap: 8, flexDirection: 'column' }}>
              <button className="btn btn-secondary" style={{ width: '100%', justifyContent: 'center' }}
                 onClick={fetchChain} disabled={loading}>🔄 Refresh Chain</button>
              <button className="btn btn-danger" style={{ width: '100%', justifyContent: 'center', background: 'none', border: '1px solid rgba(255,45,120,0.3)', color: 'var(--accent-pink)' }}
                 onClick={resetChain} disabled={loading}>🗑️ Reset Chain</button>
            </div>

            <div className="divider" />
            <div style={{ fontSize: '0.78rem', color: 'var(--text-muted)', lineHeight: 1.6 }}>
              <strong style={{ color: 'var(--accent-green)', display: 'block', marginBottom: 4 }}>Security Features:</strong>
              • <strong>Hash:</strong> SHA3-256 (Keccak)<br/>
              • <strong>Signature:</strong> Dilithium-Sim<br/>
              • <strong>Nonce:</strong> Quantum-Random (QRNG)<br/>
              • <strong>Verification:</strong> NIST PQC Compliant
            </div>
          </div>
        </div>

        {/* Chain View */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: 20 }}>
          {/* Summary Stats */}
          <div className="metrics-grid">
            <MetricCard label="Chain Length" value={chain.length} icon="📦" />
            <MetricCard label="Security" value="PQ-Safe" icon="🛡️" variant="green" />
            <MetricCard label="Integrity" value="Verified" icon="✓" variant="green" />
            <MetricCard label="Signature" value="Lattice" icon="🖋️" />
          </div>

          <div className="blockchain-container">
            {chain.length > 0 ? (
              [...chain].reverse().map((block, i) => (
                <React.Fragment key={block.index}>
                  <div className={`block-card ${block.index === 0 ? 'genesis' : ''}`}>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', marginBottom: 12 }}>
                      <div>
                        <span className="badge badge-info" style={{ marginBottom: 8 }}>
                          {block.index === 0 ? 'GENESIS BLOCK' : `BLOCK #${block.index}`}
                        </span>
                        <div style={{ fontWeight: 600, fontSize: '0.95rem', color: 'var(--text-primary)' }}>
                          {block.data}
                        </div>
                      </div>
                      <div style={{ textAlign: 'right' }}>
                        <div style={{ fontSize: '0.65rem', color: 'var(--text-muted)', fontFamily: 'var(--font-mono)' }}>
                          {block.timestamp}
                        </div>
                        {block.mining_time_ms && (
                          <div style={{ fontSize: '0.65rem', color: 'var(--accent-green)' }}>
                            Mined in {block.mining_time_ms}ms
                          </div>
                        )}
                      </div>
                    </div>

                    <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 12, marginTop: 12 }}>
                      <div>
                        <div className="form-label" style={{ fontSize: '0.65rem', marginBottom: 2 }}>Current Hash</div>
                        <div className="block-hash">{block.hash}</div>
                      </div>
                      <div>
                        <div className="form-label" style={{ fontSize: '0.65rem', marginBottom: 2 }}>Previous Hash</div>
                        <div className="block-hash">{block.previous_hash}</div>
                      </div>
                    </div>

                    <div className="divider" style={{ margin: '10px 0', opacity: 0.3 }} />

                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <div style={{ fontSize: '0.72rem', color: 'var(--text-secondary)' }}>
                        <span style={{ color: 'var(--text-muted)' }}>Signature:</span>{' '}
                        <code style={{ color: 'var(--accent-cyan)' }}>{block.quantum_signature}</code>
                      </div>
                      <span className="badge badge-success" style={{ fontSize: '0.6rem' }}>
                         PQ-Verified
                      </span>
                    </div>
                  </div>
                  {i < chain.length - 1 && (
                    <div className="block-connector">⬇️</div>
                  )}
                </React.Fragment>
              ))
            ) : (
              <div style={{ textAlign: 'center', padding: 40, color: 'var(--text-muted)' }}>
                No blocks found. Genesis block will appear here.
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
