import os
import pandas as pd
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "root123"),
    "database": os.getenv("DB_NAME", "clinica_db"),
}

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "cnes")


def import_estabelecimentos(cursor, filepath):
    df = pd.read_csv(filepath, sep=";", encoding="latin-1", dtype=str)

    df = df.rename(columns={
        "CO_CNES": "cnes_codigo",
        "NO_FANTASIA": "nome_fantasia",
        "TP_UNIDADE": "tipo_estabelecimento",
        "CO_UF": "uf",
        "CO_MUNICIPIO": "municipio",
    })

    cols = ["cnes_codigo", "nome_fantasia", "tipo_estabelecimento", "uf", "municipio"]
    for col in cols:
        if col not in df.columns:
            df[col] = None

    df = df[cols].dropna(subset=["cnes_codigo"])

    cursor.execute("DELETE FROM profissional_cnes")
    cursor.execute("DELETE FROM estabelecimento_cnes")

    sql = """INSERT INTO estabelecimento_cnes 
             (cnes_codigo, nome_fantasia, tipo_estabelecimento, uf, municipio)
             VALUES (%s, %s, %s, %s, %s)"""

    rows = [tuple(row) for row in df[cols].values]
    cursor.executemany(sql, rows)
    print(f"Estabelecimentos importados: {len(rows)}")


def import_profissionais(cursor, filepath):
    df = pd.read_csv(filepath, sep=";", encoding="latin-1", dtype=str)

    df = df.rename(columns={
        "CO_CNES": "cnes_codigo",
        "NO_PROFISSIONAL": "nome",
        "DS_CBO": "cbo",
        "QT_CARGA_HORARIA": "carga_horaria",
    })

    cols = ["cnes_codigo", "nome", "cbo", "carga_horaria"]
    for col in cols:
        if col not in df.columns:
            df[col] = None

    df = df[cols].dropna(subset=["cnes_codigo"])
    df["carga_horaria"] = pd.to_numeric(df["carga_horaria"], errors="coerce").fillna(0).astype(int)

    cursor.execute("SELECT id, cnes_codigo FROM estabelecimento_cnes")
    estab_map = {row[1]: row[0] for row in cursor.fetchall()}

    sql = """INSERT INTO profissional_cnes 
             (estabelecimento_cnes_id, nome, cbo, carga_horaria)
             VALUES (%s, %s, %s, %s)"""

    rows = []
    for _, row in df.iterrows():
        estab_id = estab_map.get(row["cnes_codigo"])
        if estab_id:
            rows.append((estab_id, row["nome"], row["cbo"], row["carga_horaria"]))

    cursor.executemany(sql, rows)
    print(f"Profissionais importados: {len(rows)}")


def main():
    estab_file = os.path.join(DATA_DIR, "estabelecimentos.csv")
    prof_file = os.path.join(DATA_DIR, "profissionais.csv")

    if not os.path.exists(estab_file):
        print(f"Arquivo não encontrado: {estab_file}")
        print("Baixe os CSVs do CNES e coloque em data/cnes/")
        return

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    try:
        import_estabelecimentos(cursor, estab_file)
        if os.path.exists(prof_file):
            import_profissionais(cursor, prof_file)
        conn.commit()
        print("Importação concluída com sucesso!")
    except Exception as e:
        conn.rollback()
        print(f"Erro na importação: {e}")
        raise
    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    main()
