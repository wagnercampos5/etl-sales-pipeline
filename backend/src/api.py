from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.src.pipeline import executar_pipeline, CAMINHO_BANCO
from backend.src.load import consultar_dashboard

app = FastAPI(title="ETL Sales Pipeline API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def status_api():
    return {"status": "online", "servico": "ETL Sales Pipeline"}

@app.get("/dashboard")
def obter_dados_dashboard():
    return consultar_dashboard(CAMINHO_BANCO)

@app.post("/executar-etl")
def rodar_etl():
    relatorio_execucao = executar_pipeline()
    dados_atualizados = consultar_dashboard(CAMINHO_BANCO)
    return {"auditoria": relatorio_execucao, "dashboard": dados_atualizados}