import streamlit as st
import pandas as pd
import plotly.express as px
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from db import execute_read

st.set_page_config(page_title="Análise CNES", page_icon="📊", layout="wide")
st.title("Análise de Dados Públicos — CNES/DataSUS")
st.markdown("Dados do Cadastro Nacional de Estabelecimentos de Saúde")

st.divider()

total_estab = execute_read("SELECT COUNT(*) as total FROM estabelecimento_cnes")[0]["total"]
total_prof = execute_read("SELECT COUNT(*) as total FROM profissional_cnes")[0]["total"]

col1, col2 = st.columns(2)
col1.metric("Total de Estabelecimentos", total_estab)
col2.metric("Total de Profissionais", total_prof)

if total_estab == 0:
    st.warning("Nenhum dado do CNES importado. Execute `python scripts/import_csv.py` primeiro.")
    st.stop()

st.divider()

# --- Estabelecimentos por tipo ---
st.subheader("Estabelecimentos por Tipo")
dados_tipo = execute_read(
    "SELECT tipo_estabelecimento, COUNT(*) as total FROM estabelecimento_cnes GROUP BY tipo_estabelecimento ORDER BY total DESC"
)
df_tipo = pd.DataFrame(dados_tipo)
fig_tipo = px.bar(df_tipo, x="tipo_estabelecimento", y="total", labels={"tipo_estabelecimento": "Tipo", "total": "Quantidade"})
st.plotly_chart(fig_tipo, use_container_width=True)

# --- Estabelecimentos por UF ---
st.subheader("Estabelecimentos por UF")
dados_uf = execute_read(
    "SELECT uf, COUNT(*) as total FROM estabelecimento_cnes GROUP BY uf ORDER BY total DESC"
)
df_uf = pd.DataFrame(dados_uf)
fig_uf = px.bar(df_uf, x="uf", y="total", labels={"uf": "UF", "total": "Quantidade"})
st.plotly_chart(fig_uf, use_container_width=True)

# --- Top 10 especialidades ---
st.subheader("Top 10 Especialidades (Profissionais)")
dados_esp = execute_read(
    "SELECT cbo, COUNT(*) as total FROM profissional_cnes GROUP BY cbo ORDER BY total DESC LIMIT 10"
)
df_esp = pd.DataFrame(dados_esp)
fig_esp = px.bar(df_esp, x="total", y="cbo", orientation="h", labels={"cbo": "Especialidade", "total": "Profissionais"})
fig_esp.update_layout(yaxis=dict(autorange="reversed"))
st.plotly_chart(fig_esp, use_container_width=True)

# --- Estatísticas de carga horária (View) ---
st.subheader("Estatísticas por Especialidade (View)")
st.caption("Dados da view `vw_estatisticas_especialidade`")
dados_view = execute_read("SELECT * FROM vw_estatisticas_especialidade ORDER BY total_profissionais DESC LIMIT 15")
df_view = pd.DataFrame(dados_view)

if not df_view.empty:
    st.dataframe(df_view, use_container_width=True)

    fig_ch = px.bar(
        df_view,
        x="especialidade",
        y=["media_carga_horaria", "max_carga_horaria", "min_carga_horaria"],
        barmode="group",
        labels={"value": "Horas", "especialidade": "Especialidade"},
        title="Carga Horária por Especialidade (Média / Máx / Mín)",
    )
    st.plotly_chart(fig_ch, use_container_width=True)

# --- Resumo estatístico ---
st.subheader("Resumo Estatístico — Carga Horária")
resumo = execute_read("""
    SELECT 
        AVG(carga_horaria) as media,
        MAX(carga_horaria) as maximo,
        MIN(carga_horaria) as minimo,
        SUM(carga_horaria) as soma,
        COUNT(*) as total
    FROM profissional_cnes
""")[0]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Média", f"{resumo['media']:.1f}h")
col2.metric("Máximo", f"{resumo['maximo']}h")
col3.metric("Mínimo", f"{resumo['minimo']}h")
col4.metric("Soma Total", f"{resumo['soma']}h")
