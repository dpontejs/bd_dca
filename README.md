# Avaliação Unidade 2 — Banco de Dados

Dashboard de gestão de clínica médica integrado ao projeto Prontuário Ágil, com análise de dados públicos do CNES/DataSUS.

## Componentes

- Diego Ponte
- Ankier
- Célio
- Guilherme

## Stack

- **Banco de dados:** MySQL 8
- **Dashboard:** Python + Streamlit
- **Gráficos:** Plotly
- **Dados públicos:** CNES/DataSUS (Abril/2026)

## Setup rápido

```bash
git clone git@github.com:dpontejs/bd_dca.git
cd bd_dca
chmod +x setup.sh
./setup.sh
```

O script faz tudo: sobe o MySQL, instala dependências, cria tabelas e insere dados iniciais.

## Setup manual (passo a passo)

### Pré-requisitos

- Docker e Docker Compose
- Python 3.10+

### 1. Subir o MySQL

```bash
docker-compose up -d
```

### 2. Instalar dependências Python

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Criar tabelas e inserir dados iniciais

```bash
python scripts/seed.py
```

### 4. Baixar e importar dados do CNES

Baixe o ZIP do DataSUS:

```
https://cnes.datasus.gov.br/EstatisticasServlet?path=BASE_DE_DADOS_CNES_202604.ZIP
```

Extraia em `data/cnes/` (deve ficar `data/cnes/BASE_DE_DADOS_CNES_202604/*.csv`).

Depois importe:

```bash
python scripts/import_csv.py
```

O script importa apenas os dados do **Rio Grande do Norte** (~7.500 estabelecimentos, ~106.000 profissionais).

### 5. Rodar o dashboard

```bash
streamlit run app/inicio.py
```

Acesse http://localhost:8501

## Integração com o Prontuário Ágil (Django)

O schema MySQL espelha os models do Prontuário Ágil. Para conectar o Django a este banco, adicione ao `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'clinica_db',
        'USER': 'root',
        'PASSWORD': 'root123',
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {'charset': 'utf8mb4'},
    }
}
```

E instale o conector: `pip install mysqlclient`

## Estrutura do Projeto

```
bd_u2/
├── README.md
├── requirements.txt
├── docker-compose.yml
├── setup.sh                   # setup automatizado
├── sql/
│   ├── 01_create_tables.sql   # 7 tabelas
│   ├── 02_create_views.sql    # view estatísticas
│   └── 03_seed_data.sql       # dados fictícios
├── data/
│   └── cnes/                  # CSVs do CNES (não versionados)
├── scripts/
│   ├── seed.py                # cria tabelas + seed via Python
│   └── import_csv.py          # importa dados CNES
└── app/
    ├── inicio.py
    ├── db.py
    └── pages/
        ├── 1_pacientes.py
        ├── 2_medicos.py
        ├── 3_agendamentos.py
        ├── 4_analise_cnes.py
        └── 5_prontuarios.py
```

## Tabelas

| Tabela | Descrição | Origem |
|--------|-----------|--------|
| `medico` | Médicos da clínica | Projeto EngSoft |
| `paciente` | Pacientes cadastrados | Projeto EngSoft |
| `horario_disponivel` | Agenda dos médicos | Projeto EngSoft |
| `agendamento` | Consultas marcadas | Projeto EngSoft |
| `prontuario` | Registros clínicos | Projeto EngSoft |
| `estabelecimento_cnes` | Estabelecimentos de saúde | CNES/DataSUS |
| `profissional_cnes` | Profissionais de saúde | CNES/DataSUS |
| `vw_estatisticas_especialidade` | View com estatísticas | Derivada |

## Fonte dos dados públicos

**CNES — Cadastro Nacional de Estabelecimentos de Saúde**
- Órgão: Ministério da Saúde / DataSUS
- Período: Abril/2026
- Download: https://cnes.datasus.gov.br/EstatisticasServlet?path=BASE_DE_DADOS_CNES_202604.ZIP
- Escopo importado: Rio Grande do Norte (UF 24)
