# Telecom Data Pipeline

Projeto desenvolvido para simular um pipeline profissional de engenharia de dados e backend.

---

# Objetivo

Automatizar:
- coleta de dados
- transformação
- persistência
- analytics
- geração de relatórios

---

# Tecnologias Utilizadas

- Python
- SQLite
- SQLAlchemy
- Pandas
- Playwright
- Scikit-Learn
- Matplotlib

---

# Funcionalidades

## RPA
- Download automatizado de arquivos
- Captura de evidências
- Automação com Playwright

## ETL
- Extração de CSV
- Transformação com Pandas
- Padronização de colunas

## Banco de Dados
- Persistência SQLite
- Estrutura relacional
- Logs de execução

## Analytics
- Clusterização com KMeans
- Geração automática de gráficos

## Integrações
- API pública do IBGE

---

# Estrutura do Projeto

```bash
src/
├── analytics/
├── db/
├── etl/
├── reports/
├── rpa/
├── services/
└── utils/
```

---

# Como Executar

## Criar ambiente virtual

```bash
python -m venv venv
```

## Ativar ambiente

```bash
venv\Scripts\activate
```

## Instalar dependências

```bash
pip install -r requirements.txt
```

## Executar pipeline

```bash
python -m src.main
```

---

# Outputs Gerados

- Banco SQLite
- Logs
- Gráficos PNG
- Evidências de automação
- Dados tratados

---

# Diferenciais Técnicos

- Arquitetura modular
- Logging profissional
- Pipeline automatizado
- Integração API externa
- Machine Learning
- Estrutura escalável

---

---

# Evidências

## Automação

![RPA](evidences/download_realizado.png)

---

## Gráfico de Clusterização

![Cluster](output/cluster_chart.png)

---

# Autor

Ryan Nunes