import React, { useState } from 'react';
import { AuthProvider, useAuth } from './contexts/AuthContext';
import Layout from './components/Layout';
import Login from './components/Login';
import Dashboard from './pages/Dashboard';
import './App.css';

const AppContent = () => {
  const { user, loading } = useAuth();
  const [currentPage, setCurrentPage] = useState('dashboard');

  if (loading) {
    return (
      <div className="app-loading">
        <div className="loading-spinner"></div>
        <p>A carregar aplicação...</p>
      </div>
    );
  }

  if (!user) {
    return <Login />;
  }

  const renderPage = () => {
    switch (currentPage) {
      case 'dashboard':
        return <Dashboard />;
      case 'services':
        return <div className="page-placeholder">Página de Serviços (em desenvolvimento)</div>;
      case 'clients':
        return <div className="page-placeholder">Página de Clientes (em desenvolvimento)</div>;
      case 'quotations':
        return <div className="page-placeholder">Página de Orçamentos (em desenvolvimento)</div>;
      case 'invoices':
        return <div className="page-placeholder">Página de Faturas (em desenvolvimento)</div>;
      case 'expenses':
        return <div className="page-placeholder">Página de Despesas (em desenvolvimento)</div>;
      case 'users':
        return <div className="page-placeholder">Página de Utilizadores (em desenvolvimento)</div>;
      default:
        return <Dashboard />;
    }
  };

  return (
    <Layout currentPage={currentPage} onPageChange={setCurrentPage}>
      {renderPage()}
    </Layout>
  );
};

function App() {
  return (
    <AuthProvider>
      <AppContent />
    </AuthProvider>
  );
}

export default App;
