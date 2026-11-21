export function KpiCards({ kpis }) {
    const formatarMoeda = (valor) =>
        Number(valor || 0).toLocaleString("pt-BR", { style: "currency", currency: "BRL"});

    return (
        <section className="kpi-grid">
            <div className="kpi-card">
                <span className="kpi-label">Faturamento Total</span>
                <strong className="kpi-value">{formatarMoeda(kpis.faturamento_total)}</strong>
            </div>
            <div className="kpi-card">
                <span className="kpi-label">Ticket Médio por Pedido</span>
                <strong className="kpi-value">{formatarMoeda(kpis.ticket_medio)}</strong>
            </div>
            <div className="kpi-card">
                <span className="kpi-label">Vendas Higienizadas</span>
                <strong className="kpi-value">{kpis.total_vendas || 0}</strong>
            </div>
        </section>
    )
}
