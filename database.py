import hashlib
import mysql.connector
from mysql.connector import Error



CONFIG = {
    "host":     "localhost",
    "port":     3306,
    "database": "padaria_tia_rosa",
    "user":     "root",
    "password": "",        
}


def hash_senha(senha: str) -> str:
    return hashlib.sha256(senha.encode("utf-8")).hexdigest()


def conectar():
    try:
        conn = mysql.connector.connect(**CONFIG)
        return conn
    except Error as e:
        print(f"\n[ERRO] Não foi possível conectar ao banco de dados.")
        print(f"       Verifique se o MySQL está rodando e se as")
        print(f"       configurações em database.py estão corretas.")
        print(f"       Detalhe: {e}\n")
        raise SystemExit(1)


def validar_login(usuario: str, senha: str):

    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT id, nome, usuario, cargo, ativo FROM usuarios "
            "WHERE usuario = %s AND senha_hash = %s",
            (usuario.strip().lower(), hash_senha(senha))
        )

        dados = cursor.fetchone()

        if dados and dados["ativo"]:
            cursor.execute(
                "INSERT INTO log_acessos (usuario_id, usuario, status) VALUES (%s, %s, 'SUCESSO')",
                (dados["id"], dados["usuario"])
            )
            conn.commit()
            return dados

        cursor.execute(
            "INSERT INTO log_acessos (usuario_id, usuario, status) VALUES (NULL, %s, 'FALHA')",
            (usuario,)
        )
        conn.commit()
        return None

    finally:
        cursor.close()
        conn.close()


def listar_usuarios():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT id, nome, usuario, cargo, ativo, criado_em FROM usuarios ORDER BY id"
        )
        rows = cursor.fetchall()
        # Formata a data no Python, evitando conflito com DATE_FORMAT do MySQL
        for r in rows:
            if r["criado_em"]:
                r["criado_em"] = r["criado_em"].strftime("%d/%m/%Y %H:%M")
        return rows
    finally:
        cursor.close()
        conn.close()


def buscar_logs(limite: int = 10):
    conn = conectar()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT usuario, status, data_hora FROM log_acessos ORDER BY id DESC LIMIT %s",
            (limite,)
        )
        rows = cursor.fetchall()
        # Formata a data no Python
        for r in rows:
            if r["data_hora"]:
                r["data_hora"] = r["data_hora"].strftime("%d/%m/%Y %H:%M:%S")
        return rows
    finally:
        cursor.close()
        conn.close()
