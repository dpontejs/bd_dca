# Avaliação Unidade 2 — Banco de Dados

Sistema de dashboard para gestão de clínica médica integrado ao projeto Prontuário Ágil, com análise de dados públicos do CNES/DataSUS.

## Componentes

- Diego Ponte
- Ankier
- Célio
- Guilherme

## Stack

- **Banco de dados:** MySQL 8
- **Dashboard:** Python + Streamlit
- **Gráficos:** Plotly
- **Dados públicos:** CNES/DataSUS (CSV)

## Como rodar

### 1. Subir o MySQL

```bash
docker-compose up -d
```

O banco `clinica_db` será criado automaticamente com as tabelas e dados iniciais.

### 2. Instalar dependências Python

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

### 3. Importar dados do CNES

Baixe os CSVs do CNES (ver seção "Dados Públicos") e coloque em `data/cnes/`, depois:

```bash
python scripts/import_csv.py
```

### 4. Rodar o dashboard

```bash
streamlit run app/main.py
```

## Dados Públicos

Os dados utilizados são do CNES (Cadastro Nacional de Estabelecimentos de Saúde), disponíveis em:
- https://dados.gov.br (buscar "CNES")
- ftp://ftp.datasus.gov.br/cnes/

Arquivos esperados em `data/cnes/`:
- `estabelecimentos.csv`
- `profissionais.csv`

## Estrutura do Projeto

```
bd_u2/
├── README.md
├── requirements.txt
├── docker-compose.yml
├── sql/
│   ├── 01_create_tables.sql
│   ├── 02_create_views.sql
│   └── 03_seed_data.sql
├── data/
│   └── cnes/
├── scripts/
│   └── import_csv.py
└── app/
    ├── main.py
    ├── db.py
    └── pages/
        ├── 1_pacientes.py
        ├── 2_medicos.py
        ├── 3_agendamentos.py
        └── 4_analise_cnes.py
```
