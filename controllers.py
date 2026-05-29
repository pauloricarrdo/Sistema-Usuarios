"""
Módulo de Controle (Controllers)
Faz a ponte entre as Views (interface) e os Models (banco de dados),
aplicando as regras de negócio.
"""

import models
import views


# ── CADASTRAR ─────────────────────────────────────────────────────────────────

def cadastrar():
    views.cabecalho("Cadastrar Usuário")

    nome     = views.input_obrigatorio("Nome")
    email    = views.input_email()
    telefone = input("  Telefone (opcional): ").strip()

    # Verifica duplicidade de e-mail antes de inserir
    if models.buscar_usuario_por_email(email):
        print(f"\n  ❌ Já existe um usuário com o e-mail '{email}'.")
        views.pausar()
        return

    try:
        usuario = models.cadastrar_usuario(nome, email, telefone)
        print("\n  ✅ Usuário cadastrado com sucesso!")
        views.exibir_usuario(usuario)
    except Exception as e:
        print(f"\n  ❌ Erro ao cadastrar: {e}")

    views.pausar()


# ── LISTAR ────────────────────────────────────────────────────────────────────

def listar():
    views.cabecalho("Lista de Usuários")
    usuarios = models.listar_usuarios()
    views.exibir_tabela_usuarios(usuarios)
    views.pausar()


# ── EDITAR ────────────────────────────────────────────────────────────────────

def editar():
    views.cabecalho("Editar Usuário")

    # Mostra a lista para o usuário saber os IDs disponíveis
    usuarios = models.listar_usuarios()
    views.exibir_tabela_usuarios(usuarios)

    if not usuarios:
        views.pausar()
        return

    usuario_id = views.input_inteiro("ID do usuário a editar")
    usuario    = models.buscar_usuario_por_id(usuario_id)

    if not usuario:
        print(f"\n  ❌ Usuário com ID {usuario_id} não encontrado.")
        views.pausar()
        return

    print(f"\n  Editando: {usuario['nome']} | {usuario['email']}")
    print("  (Deixe em branco para manter o valor atual)\n")

    nome     = input(f"  Nome [{usuario['nome']}]: ").strip() or usuario['nome']
    email    = input(f"  E-mail [{usuario['email']}]: ").strip() or usuario['email']
    telefone = input(f"  Telefone [{usuario['telefone'] or ''}]: ").strip()
    if not telefone:
        telefone = usuario['telefone'] or ""

    # Valida e-mail caso tenha sido alterado
    if email != usuario['email'] and ("@" not in email or "." not in email.split("@")[-1]):
        print("\n  ❌ E-mail inválido.")
        views.pausar()
        return

    # Verifica duplicidade do novo e-mail (ignora o próprio usuário)
    existente = models.buscar_usuario_por_email(email)
    if existente and existente['id'] != usuario_id:
        print(f"\n  ❌ O e-mail '{email}' já está em uso por outro usuário.")
        views.pausar()
        return

    try:
        usuario_atualizado = models.editar_usuario(usuario_id, nome, email, telefone)
        print("\n  ✅ Usuário atualizado com sucesso!")
        views.exibir_usuario(usuario_atualizado)
    except Exception as e:
        print(f"\n  ❌ Erro ao editar: {e}")

    views.pausar()


# ── EXCLUIR ───────────────────────────────────────────────────────────────────

def excluir():
    views.cabecalho("Excluir Usuário")

    usuarios = models.listar_usuarios()
    views.exibir_tabela_usuarios(usuarios)

    if not usuarios:
        views.pausar()
        return

    usuario_id = views.input_inteiro("ID do usuário a excluir")
    usuario    = models.buscar_usuario_por_id(usuario_id)

    if not usuario:
        print(f"\n  ❌ Usuário com ID {usuario_id} não encontrado.")
        views.pausar()
        return

    print(f"\n  Você está prestes a excluir:")
    views.exibir_usuario(usuario)

    confirmacao = input("  Confirmar exclusão? (s/N): ").strip().lower()
    if confirmacao != "s":
        print("\n  Operação cancelada.")
        views.pausar()
        return

    try:
        models.excluir_usuario(usuario_id)
        print(f"\n  ✅ Usuário '{usuario['nome']}' excluído com sucesso!")
    except Exception as e:
        print(f"\n  ❌ Erro ao excluir: {e}")

    views.pausar()


# ── BUSCAR ────────────────────────────────────────────────────────────────────

def buscar_por_id():
    views.cabecalho("Buscar Usuário por ID")

    usuario_id = views.input_inteiro("ID do usuário")
    usuario    = models.buscar_usuario_por_id(usuario_id)

    if usuario:
        print("\n  ✅ Usuário encontrado:")
        views.exibir_usuario(usuario)
    else:
        print(f"\n  ❌ Nenhum usuário encontrado com ID {usuario_id}.")

    views.pausar()
