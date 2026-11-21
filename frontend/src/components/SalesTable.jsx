export function SalesTable({ vendas }) {
    const formatarMoeda = (valor) =>
        Number(valor || 0).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });

    return (
        <section className="table-card">
            <h2>Registros Processados no Banco SQLite</h2>
            {vendas.length === 0 ? (
                <p className="empty-msg">Nenhum dado carregado ainda. Clique em "Executar Pipeline ETL" acima.</p>
            ) : (
                <div className="table-wrapper">
                    <table>
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Data</th>
                                <th>Cliente</th>
                                <th>Produto</th>
                                <th>Qtd</th>
                                <th>Unitário</th>
                                <th>Total</th>
                                <th>Categoria</th>
                            </tr>
                        </thead>
                        <tbody>
                            {vendas.map((venda) => (
                                <tr key={venda.id_venda}>
                                    <td>#{venda.id_venda}</td>
                                    <td>{venda.data}</td>
                                    <td>{venda.cliente}</td>
                                    <td>{venda.produto}</td>
                                    <td>{venda.quantidade}</td>
                                    <td>{formatarMoeda(venda.preco_unitario)}</td>
                                    <td className="valor-destaque">{formatarMoeda(venda.valor_total)}</td>
                                    <td>
                                        <span className={venda.categoria_ticket === "Alto valor" ? "badge badge-alto" : "badge badge-padrao"}>
                                            {venda.categoria_ticket}
                                        </span>
                                    </td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            )}
        </section>
    );
}

