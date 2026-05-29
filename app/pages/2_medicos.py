import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from db import execute_read, execute_query

st.set_page_config(page_title="Médicos", page_icon="🩺", layout="wide")
st.title("Gestão de Médicos")

tab_listar, tab_inserir = st.tabs(["Listar", "Inserir"])

with tab_inserir:
    with st.form("form_medico"):
        nome = st.text_input("Nome")
        crm = st.text_input("CRM", placeholder="CRM-RN-0000")
        especialidade = st.text_input("Especialidade")
        email = st.text_input("Email")
        submitted = st.form_submit_button("Cadastrar")

        if submitted and nome and crm and especialidade:
            try:
                execute_query(
                    "INSERT INTO medico (nome, crm, especialidade, email) VALUES (%s, %s, %s, %s)",
                    (nome, crm, especialidade, email),
                )
                st.success(f"Médico '{nome}' cadastrado!")
                st.rerun()
            except Exception as e:
                st.error(f"Erro: {e}")

with tab_listar:
    medicos = execute_read("SELECT * FROM medico ORDER BY nome")

    if not medicos:
        st.info("Nenhum médico cadastrado.")
    else:
        for m in medicos:
            with st.expander(f"{m['nome']} — {m['especialidade']} ({m['crm']})"):
                col1, col2 = st.columns(2)
                with col1:
                    novo_nome = st.text_input("Nome", value=m["nome"], key=f"nome_{m['id']}")
                    nova_esp = st.text_input("Especialidade", value=m["especialidade"], key=f"esp_{m['id']}")
                    novo_email = st.text_input("Email", value=m["email"] or "", key=f"email_{m['id']}")
                with col2:
                    if st.button("Salvar alterações", key=f"save_{m['id']}"):
                        execute_query(
                            "UPDATE medico SET nome=%s, especialidade=%s, email=%s WHERE id=%s",
                            (novo_nome, nova_esp, novo_email, m["id"]),
                        )
                        st.success("Atualizado!")
                        st.rerun()
                    if st.button("Remover", key=f"del_{m['id']}", type="secondary"):
                        execute_query("DELETE FROM medico WHERE id=%s", (m["id"],))
                        st.warning("Médico removido.")
                        st.rerun()
