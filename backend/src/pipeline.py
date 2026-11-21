from pathlib import Path
from backend.src.extract import extrair_dados
from backend.src.transform import transformar_dados
from backend.src.load import carregar_no_banco

BASE_DIR = Path(__file__).resolve().parent.parent
CAMINHO_CSV = str(BASE_DIR / "data" / "raw" / "vendas_brutas.csv")
CAMINHO_BANCO = str(BASE_DIR / "database" / "vendas.db")

def executar_pipeline() -> dict:
    brutos = extrair_dados(CAMINHO_CSV)
    limpos, erros = transformar_dados(brutos)
    carregar_no_banco(limpos, CAMINHO_BANCO)
    return {
        "total_lidos": len(brutos),
        "processados": len(limpos),
        "descartados": len(erros),
        "erros": erros
    }