# 🌤️ Pipeline de Dados Climáticos — OpenWeather + dbt

Pipeline ETL que coleta dados climáticos em tempo real de 10 capitais brasileiras via API, armazena em DuckDB e transforma com dbt seguindo arquitetura Medallion.

## 🏗️ Arquitetura
```
OpenWeather API → Python (extract) → DuckDB (bronze) → dbt (staging + marts)
```

## 📊 Modelos dbt

| Modelo | Tipo | Descrição |
|---|---|---|
| `stg_clima` | view | Limpeza e padronização dos dados brutos |
| `mart_resumo_cidades` | table | Temperatura média, mín, máx e vento por cidade |
| `mart_alertas` | table | Registros com condições extremas (calor, frio, vento) |

## 🛠️ Tecnologias

| Ferramenta | Uso |
|---|---|
| Python 3.12 | Extração via API REST |
| Requests | Chamadas HTTP à OpenWeather API |
| DuckDB | Banco de dados analítico local |
| dbt-duckdb | Transformações SQL com documentação |
| Git | Controle de versão |

## 📁 Estrutura
```
pipeline-clima-dbt/
├── extract/
│   └── coletar_clima.py     ← coleta da API e carga no DuckDB
├── clima_dbt/
│   └── models/
│       ├── staging/
│       │   └── stg_clima.sql
│       └── marts/
│           ├── mart_resumo_cidades.sql
│           └── mart_alertas.sql
├── .env.example             ← modelo de configuração
└── .gitignore
```

## ▶️ Como executar
```bash
# 1. Clone o repositório
git clone https://github.com/livi4oliveira/pipeline-clima-dbt

# 2. Crie e ative o ambiente virtual
python -m venv venv
venv\Scripts\activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure sua API key
cp .env.example .env
# edite o .env com sua chave da OpenWeather

# 5. Colete os dados
python extract/coletar_clima.py

# 6. Rode as transformações dbt
cd clima_dbt
dbt run
```

## 🌡️ Cidades monitoradas

São Paulo, Rio de Janeiro, Brasília, Salvador, Fortaleza,
Belo Horizonte, Manaus, Curitiba, Recife e Porto Alegre.

## 📌 Fonte dos dados

[OpenWeather API](https://openweathermap.org/api) — plano gratuito (60 chamadas/min)