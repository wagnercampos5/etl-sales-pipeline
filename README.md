# Pipeline ETL de Vendas B2B & Analytics Dashboard

Projeto prático de **Engenharia de Dados e Desenvolvimento Full-Stack**, desenvolvido integralmente para fins de estudo e consolidação de fundamentos — **escrito "na unha", linha a linha**, sem o uso de geradores automáticos de código ou bibliotecas prontas de manipulação de dados (como Pandas).

- **Aplicação Online (Front-end Vercel):** https://etl-sales-pipeline.vercel.app/
- **API REST (Back-end Render):** https://etl-sales-pipeline.onrender.com/
- **Documentação Interativa (Swagger UI):** https://etl-sales-pipeline.onrender.com/docs

---

## Motivação e Propósito de Estudo

O objetivo central deste projeto não foi criar um produto comercial final de prateleira, mas sim **dominar o fluxo completo de tratamento e entrega de dados por baixo dos panos**.

Para fixar a lógica de programação e a arquitetura de sistemas reais, optei por construir cada camada manualmente utilizando apenas recursos nativos do Python (`csv`, `pathlib`, `sqlite3`) integrados a uma API REST (`FastAPI`) e uma interface reativa (`React`):

1. **Entender a Anatomia de um Pipeline ETL:** Como extrair dados brutos, aplicar regras rígidas de limpeza e tipagem, isolar falhas sem derrubar a aplicação e persistir tudo em um banco relacional.
2. **Praticar Integração Full-Stack Real:** Conectar um motor de processamento em Python a um Front-end componentizado em React, gerenciando estados assíncronos, consumo de APIs REST e renderização dinâmica.
3. **Construir Base Técnica:** Criar o alicerce necessário para evoluir este conceito futuramente para ferramentas corporativas mais robustas (como upload dinâmico de planilhas por usuários, integração com ERPs e automações de relatórios gerenciais).

---

## O Problema Técnico Simulado

Em operações comerciais B2B, relatórios exportados de sistemas antigos ou preenchidos manualmente costumam apresentar inconsistências que quebram planilhas e distorcem indicadores financeiros:

- Nomes de clientes e produtos com espaços excedentes ou capitalização irregular;
- Valores monetários misturando padrões brasileiros (`R$ 1.250,00`) e americanos (`890.00`);
- Registros corrompidos com preços inválidos, quantidades zeradas ou campos obrigatórios vazios.

O pipeline automatiza a higienização desses registros, calcula indicadores financeiros diretamente via consultas SQL e isola as linhas inválidas em um painel de auditoria rastreável.

---

## Demonstração Visual

### 1. Estado Inicial (Antes da Execução do Pipeline)
Interface conectada à API aguardando o disparo do fluxo ETL, com indicadores zerados e banco relacional vazio:

<img width="1366" height="768" alt="dashboard-inicial png" src="https://github.com/user-attachments/assets/56339d4c-9504-4f20-9cc0-4d8de7d9aef1" />

### 2. Pós-Processamento (KPIs, Dados Higienizados e Auditoria)
Resultado exibido após o acionamento da rota `POST /executar-etl`: indicadores financeiros calculados via SQL, registros padronizados na tabela e isolamento dos 3 registros corrompidos no painel de auditoria:

<img width="1366" height="969" alt="dashboard-processado png" src="https://github.com/user-attachments/assets/2bbbd5e1-79c4-494a-9155-7082268eb1f9" />
---

## Arquitetura e Fluxo de Dados

O sistema foi estruturado em camadas desacopladas seguindo o fluxo **Extract -> Transform -> Load -> Serve -> Visualize**:

```text
[vendas_brutas.csv] 
       │
       ▼  1. Extract (extract.py)
Leitura UTF-8 via csv.DictReader + carimbo da linha de origem
       │
       ▼  2. Transform (transform.py)
Padronização de strings, conversão monetária (BRL/USD), cálculo de total,
classificação de ticket e isolamento de exceções (try/except)
       │
       ▼  3. Load (load.py)
Persistência idempotente em SQLite (INSERT OR REPLACE) e agregações SQL
       │
       ▼  4. API REST (api.py - FastAPI)
Exposição dos endpoints /dashboard (GET) e /executar-etl (POST) com CORS
       │
       ▼  5. Dashboard (Frontend React + Vite)
Exibição de KPIs, tabela responsiva e painel de auditoria de qualidade
```

---

## Stack Tecnológica

- **Linguagem & Motor ETL:** Python 3 (`csv`, `pathlib`, `sqlite3`)
- **Back-end & API REST:** FastAPI + Uvicorn
- **Banco de Dados:** SQLite (consultas de agregação `SUM`, `AVG`, `COUNT` e `COALESCE`)
- **Front-end:** React + Vite + CSS3 (Grid/Flexbox responsivo)
- **Deploy:** Render (API Python) + Vercel (Interface React)

---

## Como Executar Localmente

### 1. Clonar o repositório
```bash
git clone git clone https://github.com/wagnercampos5/etl-sales-pipeline.git
cd etl-sales-pipeline
```

### 2. Configurar e iniciar o Back-end (Python / FastAPI)
```bash
python -m venv backend/venv

# No Windows (PowerShell):
.\backend\venv\Scripts\activate

# No Linux/macOS:
source backend/venv/bin/activate

pip install -r backend/requirements.txt
uvicorn backend.src.api:app --reload
```
A API estará disponível em `http://127.0.0.1:8000` (e a documentação interativa em `http://127.0.0.1:8000/docs`).

### 3. Configurar e iniciar o Front-end (React / Vite)
Em um novo terminal:
```bash
cd frontend
npm install
npm run dev
```
Acesse `http://localhost:5173` no navegador e clique em **Executar Pipeline ETL** para processar os dados e visualizar os indicadores e logs de auditoria.

---

## Estrutura de Diretórios

```text
etl-sales-pipeline/
├── backend/
│   ├── data/raw/vendas_brutas.csv    # Base bruta de entrada com cenários de erro
│   ├── database/                     # Armazenamento local do banco SQLite
│   ├── src/
│   │   ├── extract.py                # Extração e rastreamento de linha
│   │   ├── transform.py              # Regras de limpeza, tipagem e auditoria
│   │   ├── load.py                   # Criação de schema, carga e queries SQL
│   │   ├── pipeline.py               # Orquestrador do fluxo ETL
│   │   └── api.py                    # Rotas FastAPI e configuração de CORS
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── KpiCards.jsx          # Cards de Faturamento, Ticket Médio e Volume
│   │   │   ├── SalesTable.jsx        # Tabela de vendas higienizadas
│   │   │   └── ErrorLogs.jsx         # Painel de auditoria de linhas descartadas
│   │   ├── App.jsx                   # Gerenciamento de estado e integração API
│   │   └── App.css                   # Estilização do Dashboard
│   └── package.json
├── .gitignore
└── README.md
```

---

## Autor

Desenvolvido por **Wagner Campos** — [LinkedIn](https://linkedin.com/in/wagnercampos5)
