import { useState, useEffect } from "react";
import { KpiCards } from "./components/KpiCards";
import { SalesTable } from "./components/SalesTable";
import { ErrorLogs } from "./components/ErrorLogs";
import "./App.css";

const API_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export default function App() {
  const [kpis, setKpis] = useState({ faturamento_total: 0, ticket_medio: 0, total_vendas: 0 });
  const [vendas, setVendas] = useState([]);
  const [auditoria, setAuditoria] = useState(null);
  const [carregando, setCarregando] = useState(false);

  const carregarDashboard = async () => {
    try {
      const resposta = await fetch(`${API_URL}/dashboard`);
      const dados = await resposta.json();
      setKpis (dados.kpis);
      setVendas(dados.vendas);
    } catch (erro) {
      console.error("Erro ao carregar dashboard:", erro);
    }
  };

  useEffect(() => {
    carregarDashboard();
  }, []);

  const executarPipeline = async () => {
    setCarregando(true);
    try {
      const resposta = await fetch(`${API_URL}/executar-etl`, { method: "POST" });
      const dados = await resposta.json();
      setAuditoria(dados.auditoria);
      setKpis(dados.dashboard.kpis);
      setVendas(dados.dashboard.vendas);
    } catch (erro) {
      console.error("Erro ao executar pipeline: ", erro);
    } finally {
      setCarregando(false);
    }
  };

  return(
    <div className="container">
      <header className="header">
        <div>
          <h1>Pipeline ETL de Vendas B2B</h1>
          <p>Extração CSV, Higienização Python, persistência SQLite e Analytics</p>
        </div>
        <button className="btn-etl" onClick={executarPipeline} disabled={carregando}>
          {carregando ? "Processando ETL..." : "Executar Pipeline ETL"}
        </button>
      </header>
      <main>
        <KpiCards kpis={kpis} />
        <SalesTable vendas={vendas} />
        <ErrorLogs auditoria={auditoria} />
      </main>
    </div>
  );
}