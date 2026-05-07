import React, { useState } from 'react';
import './index.css';
import Sidebar from './components/Sidebar';
import BB84Page from './pages/BB84Page';
import QRNGPage from './pages/QRNGPage';
import EntanglementPage from './pages/EntanglementPage';
import GroverPage from './pages/GroverPage';
import LatticePage from './pages/LatticePage';
import BlockchainPage from './pages/BlockchainPage';
import PerformancePage from './pages/PerformancePage';
import DashboardPage from './pages/DashboardPage';

export default function App() {
  const [activePage, setActivePage] = useState('dashboard');

  const pages = {
    dashboard: <DashboardPage onNavigate={setActivePage} />,
    bb84: <BB84Page />,
    qrng: <QRNGPage />,
    entanglement: <EntanglementPage />,
    grover: <GroverPage />,
    lattice: <LatticePage />,
    blockchain: <BlockchainPage />,
    performance: <PerformancePage />,
  };

  return (
    <div className="app-shell">
      <Sidebar activePage={activePage} onNavigate={setActivePage} />
      <main className="main-content">
        {pages[activePage] || pages['dashboard']}
      </main>
    </div>
  );
}
