# 📊 Análise de Market Share e Performance Comercial

## 🧠 Visão Geral

Este projeto implementa um pipeline completo de dados com foco em análise de performance comercial, permitindo avaliar métricas estratégicas como:

* Receita total
* Volume de vendas
* Participação de mercado (Market Share)
* Crescimento mês a mês (MoM - Month over Month)

A solução segue a arquitetura **Medallion (Bronze, Silver, Gold)**, garantindo organização, qualidade e escalabilidade dos dados.

O pipeline foi desenvolvido em Python, com armazenamento em PostgreSQL e visualização final em um dashboard interativo no Looker Studio.

---

## 🎯 Objetivo

Transformar dados brutos de vendas em informações analíticas que apoiem a tomada de decisão, permitindo:

* Comparação de performance entre empresas
* Identificação de tendências de crescimento
* Análise regional de vendas
* Monitoramento de participação de mercado

---

## 🚀 Tecnologias Utilizadas

* **Python** (Pandas) → processamento e transformação de dados
* **PostgreSQL** → armazenamento e modelagem analítica
* **SQL** → criação de métricas e análises (incluindo window functions)
* **Looker Studio** → visualização e dashboard interativo
* **Git & GitHub** → versionamento e controle de código

---

## 🏗️ Arquitetura de Dados (Medallion)

### 🔹 Bronze Layer (Raw Data)

* Dados brutos ingeridos diretamente dos arquivos CSV
* Nenhuma transformação aplicada
* Fonte de verdade inicial

---

### 🔹 Silver Layer (Data Cleaning)

Responsável por garantir qualidade e consistência dos dados:

* Conversão de tipos (strings → numéricos/datas)
* Tratamento de valores inconsistentes
* Padronização de colunas
* Preparação para joins

---

### 🔹 Gold Layer (Analytical Data)

Camada final para consumo analítico:

* Junção das tabelas (Fato + Dimensões)
* Criação de métricas:

  * Receita (`volume * preço`)
  * Volume total
* Agregações por tempo, empresa e região
* Dataset final utilizado no dashboard

---

## 🔄 Pipeline de Dados

O fluxo completo segue as etapas abaixo:

1. **Extract**

   * Leitura dos arquivos CSV da camada Bronze

2. **Transform - Silver**

   * Limpeza e tipagem dos dados
   * Correção de inconsistências

3. **Transform - Gold**

   * Integração entre tabelas
   * Criação de dataset analítico consolidado

4. **Load**

   * Inserção dos dados no PostgreSQL

5. **SQL Analytics**

   * Criação de uma view analítica contendo:

     * Market Share
     * Crescimento MoM utilizando funções de janela (`LAG`)

---

## 📊 Dashboard Interativo

🔗 **Acesse o dashboard:**
https://datastudio.google.com/u/0/reporting/0b66051e-32f4-4018-9db2-1ed38901b4ce/page/eHKwF

### Funcionalidades:

* 📈 Evolução da receita ao longo do tempo
* 🥇 Participação de mercado por empresa
* 📉 Crescimento mês a mês (MoM)
* 🧱 Análise por região (brick)
* 🎛️ Filtros dinâmicos:

  * Mês
  * Empresa
  * Região

---

## 📁 Estrutura do Projeto

```
├── data/
│   ├── bronze/        # dados brutos
│   ├── silver/        # dados tratados
│   └── gold/          # dados analíticos
│
├── src/
│   ├── extract/       # ingestão de dados
│   ├── transform/     # transformações (silver/gold)
│   ├── load/          # carga no banco
│   ├── database/      # conexão com PostgreSQL
│   └── utils/         # funções auxiliares
│
├── sql/
│   └── views.sql      # queries analíticas
│
├── main.py            # orquestração do pipeline
├── requirements.txt
└── README.md
```

---

## ⚙️ Como Executar o Projeto

### 1. Clonar o repositório

```
git clone <seu-repositorio>
cd <seu-repositorio>
```

---

### 2. Criar ambiente virtual

```
python -m venv venv
venv\Scripts\activate  # Windows
```

---

### 3. Instalar dependências

```
pip install -r requirements.txt
```

---

### 4. Configurar variáveis de ambiente

Crie um arquivo `.env` com:

```
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_HOST=localhost
DB_PORT=5432
DB_NAME=seu_banco
```

---

### 5. Executar pipeline

```
python -m src.transform.transform_gold
```

---

### 6. Carregar dados no PostgreSQL

```
python -m src.load.load_postgres
```

---

## 📈 Principais Métricas

* **Receita Total** → soma de vendas
* **Volume Total** → quantidade vendida
* **Market Share (%)** → participação relativa por empresa
* **Crescimento MoM (%)** → variação mensal da receita

---

## 🧠 Principais Insights Possíveis

* Identificação de líderes de mercado
* Análise de crescimento ou retração por empresa
* Regiões com maior concentração de vendas
* Tendências sazonais de receita

---

## 🔮 Melhorias Futuras

* Automatização do pipeline (Airflow ou scheduler)
* Deploy em ambiente cloud (AWS/GCP)
* Integração com fontes de dados externas (APIs)
* Monitoramento de qualidade de dados
* Versionamento de dados (Data Versioning)

---

## 👨‍💻 Autor

**Leonardo Lima**

---

## ⭐ Considerações Finais

Este projeto demonstra na prática:

* Construção de pipelines de dados (ETL)
* Aplicação de arquitetura Medallion
* Modelagem analítica
* Uso de SQL avançado (window functions)
* Criação de dashboards interativos
* Boas práticas de versionamento com Git

---
