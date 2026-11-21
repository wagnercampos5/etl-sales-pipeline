export function ErrorLogs({ auditoria }) {
    if (!auditoria) return null;

    return (
        <section className="audit-card">
            <div className="audit-header">
                <h3>Auditoria de Qualidade (Pipeline ETL)</h3>
                <span className="audit-summary">
                    Lidos: {auditoria.total_lidos} | Processados: {auditoria.processados} | Descartados: {auditoria.descartados}
                </span>
            </div>

            {auditoria.erros.length > 0 && (
                <ul className="error-list">
                    {auditoria.erros.map((mensagem, index) => (
                        <li key={index}>{mensagem}</li>
                    ))}
                </ul>
            )}
        </section>
    );
}