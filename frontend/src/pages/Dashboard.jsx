import React, { useState, useEffect } from 'react';
import { useAuth } from '../contexts/AuthContext';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { 
  Calendar, 
  Users, 
  FileText, 
  CreditCard, 
  TrendingUp, 
  Clock,
  CheckCircle,
  AlertCircle,
  DollarSign
} from 'lucide-react';
import './Dashboard.css';

const Dashboard = () => {
  const { token } = useAuth();
  const [stats, setStats] = useState({
    services: { total: 0, pending: 0, in_progress: 0, completed: 0 },
    clients: { total: 0 },
    quotations: { total: 0, pending: 0, approved: 0 },
    invoices: { total: 0, pending: 0, paid: 0, overdue: 0 },
    revenue: { total: 0, monthly: 0 }
  });
  const [recentServices, setRecentServices] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const headers = {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      };

      // Buscar dados em paralelo
      const [servicesRes, clientsRes, quotationsRes, invoicesRes] = await Promise.all([
        fetch('/api/services/', { headers }),
        fetch('/api/clients/', { headers }),
        fetch('/api/quotations/', { headers }),
        fetch('/api/invoices/', { headers })
      ]);

      if (servicesRes.ok && clientsRes.ok && quotationsRes.ok && invoicesRes.ok) {
        const [services, clients, quotations, invoices] = await Promise.all([
          servicesRes.json(),
          clientsRes.json(),
          quotationsRes.json(),
          invoicesRes.json()
        ]);

        // Calcular estatísticas
        const serviceStats = {
          total: services.length,
          pending: services.filter(s => s.status === 'pending').length,
          in_progress: services.filter(s => s.status === 'in_progress').length,
          completed: services.filter(s => s.status === 'completed').length
        };

        const quotationStats = {
          total: quotations.length,
          pending: quotations.filter(q => q.status === 'sent').length,
          approved: quotations.filter(q => q.status === 'approved').length
        };

        const invoiceStats = {
          total: invoices.length,
          pending: invoices.filter(i => i.status === 'pending').length,
          paid: invoices.filter(i => i.status === 'paid').length,
          overdue: invoices.filter(i => i.status === 'overdue').length
        };

        const totalRevenue = invoices
          .filter(i => i.status === 'paid')
          .reduce((sum, i) => sum + i.total_amount, 0);

        const currentMonth = new Date().getMonth();
        const currentYear = new Date().getFullYear();
        const monthlyRevenue = invoices
          .filter(i => {
            if (i.status !== 'paid' || !i.payment_date) return false;
            const paymentDate = new Date(i.payment_date);
            return paymentDate.getMonth() === currentMonth && paymentDate.getFullYear() === currentYear;
          })
          .reduce((sum, i) => sum + i.total_amount, 0);

        setStats({
          services: serviceStats,
          clients: { total: clients.length },
          quotations: quotationStats,
          invoices: invoiceStats,
          revenue: { total: totalRevenue, monthly: monthlyRevenue }
        });

        // Serviços recentes (últimos 5)
        const recent = services
          .sort((a, b) => new Date(b.created_at) - new Date(a.created_at))
          .slice(0, 5);
        setRecentServices(recent);
      }
    } catch (error) {
      console.error('Erro ao buscar dados do dashboard:', error);
    } finally {
      setLoading(false);
    }
  };

  const getStatusBadge = (status) => {
    const statusConfig = {
      pending: { label: 'Pendente', variant: 'secondary', icon: Clock },
      in_progress: { label: 'Em Execução', variant: 'default', icon: AlertCircle },
      completed: { label: 'Concluído', variant: 'success', icon: CheckCircle }
    };

    const config = statusConfig[status] || statusConfig.pending;
    const Icon = config.icon;

    return (
      <Badge variant={config.variant} className="flex items-center gap-1">
        <Icon size={12} />
        {config.label}
      </Badge>
    );
  };

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('pt-PT', {
      style: 'currency',
      currency: 'EUR'
    }).format(amount);
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('pt-PT');
  };

  if (loading) {
    return (
      <div className="dashboard-loading">
        <div className="loading-spinner"></div>
        <p>A carregar dashboard...</p>
      </div>
    );
  }

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>Dashboard</h1>
        <p>Visão geral do sistema de gestão de serviços</p>
      </div>

      {/* Estatísticas principais */}
      <div className="stats-grid">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total de Serviços</CardTitle>
            <Calendar className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.services.total}</div>
            <div className="text-xs text-muted-foreground mt-1">
              {stats.services.pending} pendentes, {stats.services.in_progress} em execução
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Clientes</CardTitle>
            <Users className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.clients.total}</div>
            <div className="text-xs text-muted-foreground mt-1">
              Clientes registados
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Orçamentos</CardTitle>
            <FileText className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.quotations.total}</div>
            <div className="text-xs text-muted-foreground mt-1">
              {stats.quotations.pending} pendentes, {stats.quotations.approved} aprovados
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Faturas</CardTitle>
            <CreditCard className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.invoices.total}</div>
            <div className="text-xs text-muted-foreground mt-1">
              {stats.invoices.pending} pendentes, {stats.invoices.overdue} em atraso
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Receita Total</CardTitle>
            <DollarSign className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{formatCurrency(stats.revenue.total)}</div>
            <div className="text-xs text-muted-foreground mt-1">
              {formatCurrency(stats.revenue.monthly)} este mês
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Serviços Concluídos</CardTitle>
            <CheckCircle className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.services.completed}</div>
            <div className="text-xs text-muted-foreground mt-1">
              Taxa de conclusão: {stats.services.total > 0 ? Math.round((stats.services.completed / stats.services.total) * 100) : 0}%
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Serviços recentes */}
      <Card className="recent-services">
        <CardHeader>
          <CardTitle>Serviços Recentes</CardTitle>
          <CardDescription>
            Últimos serviços registados no sistema
          </CardDescription>
        </CardHeader>
        <CardContent>
          {recentServices.length > 0 ? (
            <div className="services-list">
              {recentServices.map((service) => (
                <div key={service.id} className="service-item">
                  <div className="service-info">
                    <h4 className="service-title">{service.title}</h4>
                    <p className="service-client">{service.client?.name}</p>
                    <p className="service-date">
                      Criado em {formatDate(service.created_at)}
                    </p>
                  </div>
                  <div className="service-status">
                    {getStatusBadge(service.status)}
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <p className="no-services">Nenhum serviço encontrado</p>
          )}
        </CardContent>
      </Card>
    </div>
  );
};

export default Dashboard;

