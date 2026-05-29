import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from db import get_connection

st.set_page_config(
    page_title="Prontuário Ágil - Dashboard",
    page_icon="🏥",
    layout="wide",
)

st.title("Prontuário Ágil — Dashboard de Gestão")
st.markdown("Sistema de gestão de clínica médica com análise de dados públicos do CNES/DataSUS.")

st.divider()

try:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
    st.success("Conectado ao banco de dados MySQL")
except Exception as e:
    st.error(f"Erro ao conectar ao banco: {e}")
    st.stop()

col1, col2, col3 = st.columns(3)

from db import execute_read

with col1:
    total_pacientes = execute_read("SELECT COUNT(*) as total FROM paciente")[0]["total"]
    st.metric("Pacientes", total_pacientes)

with col2:
    total_medicos = execute_read("SELECT COUNT(*) as total FROM medico")[0]["total"]
    st.metric("Médicos", total_medicos)

with col3:
    total_agendamentos = execute_read("SELECT COUNT(*) as total FROM agendamento WHERE status != 'CANCELADO'")[0]["total"]
    st.metric("Agendamentos Ativos", total_agendamentos)

st.divider()
st.markdown("### Navegação")
st.markdown("""
Use o menu lateral para acessar:
- **Pacientes** — Cadastro e gestão de pacientes
- **Médicos** — Cadastro e gestão de médicos
- **Agendamentos** — Gestão de consultas
- **Análise CNES** — Dados públicos e estatísticas
""")
