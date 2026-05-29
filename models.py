"""
Módulo de Modelos (Models)
Contém todas as operações CRUD para a entidade Usuário.
"""

from database import conectar


# ── CREATE ──────────────────────────────────────────────────────────────────

def cadastrar_usuario(nome: str, email: str, telefone: str = "") -> dict:
    """
    Cadastra um novo usuário.
    Retorna o usuário criado ou lança uma exceção em caso de erro.
    """
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO usuarios (nome, email, telefone) VALUES (?, ?, ?)",
            (nome.strip(), email.strip().lower(), telefone.strip())
        )
        conn.commit()
        usuario_id = cursor.lastrowid
        return buscar_usuario_por_id(usuario_id)
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()


# ── READ ─────────────────────────────────────────────────────────────────────

def listar_usuarios() -> list:
    """Retorna todos os usuários cadastrados."""
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios ORDER BY nome")
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]


def buscar_usuario_por_id(usuario_id: int) -> dict | None:
    """Busca um usuário pelo ID. Retorna None se não encontrado."""
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE id = ?", (usuario_id,))
    row = cursor.fetchone()
    conn.close()

    return dict(row) if row else None


def buscar_usuario_por_email(email: str) -> dict | None:
    """Busca um usuário pelo e-mail. Retorna None se não encontrado."""
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM usuarios WHERE email = ?",
        (email.strip().lower(),)
    )
    row = cursor.fetchone()
    conn.close()

    return dict(row) if row else None


# ── UPDATE ───────────────────────────────────────────────────────────────────

def editar_usuario(usuario_id: int, nome: str, email: str, telefone: str = "") -> dict:
    """
    Atualiza os dados de um usuário existente.
    Retorna o usuário atualizado ou lança uma exceção.
    """
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            UPDATE usuarios
               SET nome = ?, email = ?, telefone = ?
             WHERE id = ?
            """,
            (nome.strip(), email.strip().lower(), telefone.strip(), usuario_id)
        )

        if cursor.rowcount == 0:
            raise ValueError(f"Usuário com ID {usuario_id} não encontrado.")

        conn.commit()
        return buscar_usuario_por_id(usuario_id)
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()


# ── DELETE ───────────────────────────────────────────────────────────────────

def excluir_usuario(usuario_id: int) -> bool:
    """
    Exclui um usuário pelo ID.
    Retorna True se excluído com sucesso, False se não encontrado.
    """
    conn = conectar()
    cursor = conn.cursor()

    try:
        cursor.execute("DELETE FROM usuarios WHERE id = ?", (usuario_id,))
        removido = cursor.rowcount > 0
        conn.commit()
        return removido
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()
