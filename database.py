import sqlite3
from datetime import datetime

def conectar_bd():
    return sqlite3.connect("monitoramento_praias.db")

def inicializar_bd():
    """Cria a tabela de registros se ela não existir."""
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registros_poluicao (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            local TEXT,
            tipo_residuo TEXT,
            quantidade INTEGER
        )
    """)
    conn.commit()
    conn.close()

def salvar_detectado(local, tipo_residuo, quantidade):
    """Salva um alerta de lixo no banco de dados."""
    conn = conectar_bd()
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO registros_poluicao (timestamp, local, tipo_residuo, quantidade)
        VALUES (?, ?, ?, ?)
    """, (timestamp, local, tipo_residuo, quantidade))
    conn.commit()
    conn.close()

def obter_historico():
    """Recupera todos os registros para exibir no dashboard."""
    conn = conectar_bd()
    cursor = conn.cursor()
    cursor.execute("SELECT timestamp, local, tipo_residuo, quantidade FROM registros_poluicao ORDER BY id DESC")
    dados = cursor.fetchall()
    conn.close()
    return dados

inicializar_bd()