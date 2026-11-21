import sqlite3
from pathlib import Path

def carregar_no_banco(dados_limpos: list[dict], caminho_banco: str) -> None:
    Path(caminho_banco).parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(caminho_banco) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vendas (
                id_venda INTEGER PRIMARY KEY,
                data TEXT NOT NULL,
                cliente TEXT NOT NULL,
                produto TEXT NOT NULL, 
                quantidade INTEGER NOT NULL, 
                preco_unitario REAL NOT NULL,
                valor_total REAL NOT NULL,
                categoria_ticket TEXT NOT NULL
            )
        """)

        for venda in dados_limpos:
            cursor.execute("""
                INSERT OR REPLACE INTO vendas
                (id_venda, data, cliente, produto, quantidade, preco_unitario, valor_total, categoria_ticket)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                venda["id_venda"], venda["data"], venda["cliente"], venda["produto"],
                venda["quantidade"], venda["preco_unitario"], venda["valor_total"], venda["categoria_ticket"]
            ))
        conn.commit()

def consultar_dashboard(caminho_banco: str) -> dict:
    if not Path(caminho_banco).exists():
        return {"kpis": {"faturamento_total": 0, "ticket_medio": 0, "total_vendas": 0,}, "vendas": []}
    with sqlite3.connect(caminho_banco) as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM vendas ORDER BY data DESC, id_venda DESC")
        vendas = [dict(linha) for linha in cursor.fetchall()]
        cursor.execute("SELECT COALESCE(SUM(valor_total), 0), COALESCE(AVG(valor_total), 0), COUNT(*) FROM vendas")
        faturamento, ticket_medio, total_vendas = cursor.fetchone()
        return {
            "kpis": {"faturamento_total": round(faturamento, 2), "ticket_medio": round(ticket_medio, 2), "total_vendas": total_vendas},
            "vendas": vendas
        }