import csv
from pathlib import Path

def extrair_dados(caminho_arquivo: str) -> list[dict]:
    arquivo = Path(caminho_arquivo)
    if not arquivo.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")

    dados_brutos = []
    with open(arquivo, mode="r", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        for numero_linha, linha in enumerate(leitor, start=2):
            linha["linha_origem"] = numero_linha
            dados_brutos.append(linha)
    return dados_brutos