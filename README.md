# Multi-Agent SaaS - Data Analytics & RAG

Sistema multi-agente de inteligencia artificial que combina **RAG (Retrieval-Augmented Generation)** com **analise avancada de dados CSV**, gerando relatorios PDF automatizados.

## Arquitetura

```
                    FastAPI API
                   /           \
         CrewAI Agents      Data Pipeline
         /      |    \       /    |    \
   RAG Agent  Responder  Analyst  CSV  Charts
       |                       /   |    \
   pgvector DB         Insights  Plots  PDF
    (semantic search)         (ReportLab)
```

## Tecnologias

| Camada | Stack |
|---|---|
| **Framework** | FastAPI + Uvicorn |
| **LLM** | Ollama (Llama 3.2:1b) |
| **Multi-Agent** | CrewAI |
| **Embeddings** | Sentence Transformers (all-MiniLM-L6-v2) |
| **Vector DB** | PostgreSQL + pgvector |
| **Data** | Pandas, NumPy |
| **Visualizacao** | Matplotlib, Seaborn |
| **Relatorios** | ReportLab (PDF) |
| **ORM** | SQLAlchemy (core engine) |

## Funcionalidades

- **Busca semantica com RAG** — ingestao de textos com embeddings e recuperacao por similaridade vetorial
- **Analise automatica de CSV** — deteccao de nulos, correlacoes, outliers e distribuicoes
- **Geracao de graficos** — histogramas, mapas de correlacao com insights via LLM
- **Relatorio PDF** — documento profissional com resumo, insights e dashboard visual
- **Multi-agent orchestrator** — CrewAI coordena RAG Retriever, Responder e Analyst

## Instalacao

### 1. Pre-requisitos

- Python 3.10+
- Ollama instalado e rodando (`ollama pull llama3.2:1b`)
- PostgreSQL com extensao **pgvector**

### 2. Configure o banco

```sql
CREATE DATABASE rag_agent_db;
\c rag_agent_db
CREATE EXTENSION vector;

CREATE TABLE IF NOT EXISTS embeddings (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    embedding VECTOR(384)
);
```

### 3. Instale as dependencias

```bash
pip install -r requirements.txt
```

### 4. Configure as variaveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
DATABASE_URL=postgresql://usuario:senha@host:5432/rag_agent_db
```

### 5. Inicie o servidor

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

## API Endpoints

### POST `/upload`
Salva um texto no banco vetorial para busca semantica.

```bash
curl -X POST "http://localhost:5000/upload?text=Seu+aqui+texto"
```

### POST `/ask`
Faz uma pergunta ao sistema multi-agente usando RAG.

```bash
curl -X POST "http://localhost:5000/ask?question=Sua+pergunta"
```

### POST `/upload-csv`
Envia um arquivo CSV para analise completa, gerando graficos e relatorio PDF.

```bash
curl -X POST -F "file=@dados.csv" http://localhost:5000/upload-csv
```

**Resposta:**
```json
{
    "message": "Analise concluida",
    "report": "report.pdf"
}
```

## Estrutura do Projeto

```
app/
├── main.py                    # FastAPI - endpoints principais
├── requirements.txt           # Dependencias Python
│
├── agents/
│   ├── crew.py                # Orquestracao CrewAI
│   ├── rag_agent.py           # Agente de busca semantica
│   ├── responder.py           # Agente de resposta
│   ├── analyst.py             # Agente analista senior
│   └── ingestor.py            # Agente de ingestao
│
├── services/
│   ├── embeddings.py          # Geracao de embeddings
│   ├── rag_pipeline.py        # Pipeline de recuperacao RAG
│   ├── full_analysis.py       # Orquestrador da analise CSV
│   ├── data_processor.py      # Processamento de dados (Pandas)
│   ├── charts.py              # Geracao de graficos
│   ├── chart_insights.py      # Insights LLM por variavel
│   ├── insights.py            # Insights gerais via LLM
│   ├── report_generator.py    # Gerador de PDF (ReportLab)
│   └── llm.py                 # Wrapper do modelo LLM
│
├── database/
│   └── connection.py          # Conexao PostgreSQL + pgvector
│
├── llm/
│   └── llm.py                 # Config do ChatOllama
│
├── data/                      # Arquivos CSV enviados
└── charts/                    # Graficos gerados (.png)
```

## Fluxo de Analise CSV

1. Usuario envia arquivo CSV via `/upload-csv`
2. `full_analysis.py` orquestra o pipeline:
   - Carrega e analisa os dados com Pandas
   - Detecta nulos, correlacoes e outliers
   - Gera histograms das primeiras 3 colunas numericas
   - Mapa de correlacao entre variaveis
3. Cada grafico recebe um **insight via LLM**
4. Resumo estatistico + insights sao compilados pelo LLM
5. Relatorio PDF e gerado com ReportLab
6. Caminho do PDF e retornado ao usuario

## Fluxo RAG

1. Texto e enviado via `/upload`
2. Embedding e gerado com `all-MiniLM-L6-v2`
3. Vetor e armazenado no PostgreSQL via pgvector
4. Ao perguntar via `/ask`:
   - Embedding da pergunta e calculado
   - Busca por similaridade cosseno (`<->` no pgvector)
   - Top 5 documentos mais relevantes sao recuperados
   - CrewAI coordena os agentes para gerar resposta

## Modelos LLM Disponiveis

O sistema usa Ollama localmente. Modelos suportados:

| Modelo | Tamanho | Uso Padrao |
|---|---|---|
| llama3.2:1b | ~1GB | Default (todos os agentes) |
| phi3, mistral | ~4GB | Alternativos |

Para trocar o modelo, edite `llm="ollama/nome"` nos agents ou `llm/llm.py`.

## Licenca

Projeto educacional / SaaS interno.
