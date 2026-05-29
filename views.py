"""
Módulo de Visualização (Views)
Responsável pela exibição de dados e coleta de entradas do usuário.
"""

import os


# ── HELPERS DE EXIBIÇÃO ───────────────────────────────────────────────────────

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def cabecalho(titulo: str):
    print("\n" + "=" * 50)
    print(f"  {titulo.upper()}")
    print("=" * 50)


def exibir_usuario(usuario: dict):
    """Exibe um único usuário de forma formatada."""
    print(f"""
  ID       : {usuario['id']}
  Nome     : {usuario['nome']}
  E-mail   : {usuario['email']}
  Telefone : {usuario['telefone'] or '(não informado)'}
  Cadastro : {usuario['criado_em']}
""")


def exibir_tabela_usuarios(usuarios: list):
    """Exibe a lista de usuários em formato de tabela."""
    if not usuarios:
        print("\n  Nenhum usuário cadastrado.\n")
        return

    linha = "-" * 70
    print(f"\n{linha}")
    print(f"  {'ID':<5} {'Nome':<25} {'E-mail':<25} {'Telefone':<12}")
    print(linha)

    for u in usuarios:
        print(
            f"  {u['id']:<5} "
            f"{u['nome'][:23]:<25} "
            f"{u['email'][:23]:<25} "
            f"{(u['telefone'] or '-')[:12]:<12}"
        )

    print(f"{linha}")
    print(f"  Total: {len(usuarios)} usuário(s)\n")


def menu_principal() -> str:
    """Exibe o menu principal e retorna a opção escolhida."""
    cabecalho("Sistema de Cadastro de Usuários")
    print("  [1] Cadastrar usuário")
    print("  [2] Listar usuários")
    print("  [3] Editar usuário")
    print("  [4] Excluir usuário")
    print("  [5] Buscar por ID")
    print("  [0] Sair")
    print()
    return input("  Escolha uma opção: ").strip()


# ── HELPERS DE ENTRADA ────────────────────────────────────────────────────────

def input_obrigatorio(campo: str) -> str:
    """Solicita um campo obrigatório até que o usuário informe algo."""
    while True:
        valor = input(f"  {campo}: ").strip()
        if valor:
            return valor
        print(f"  ⚠  {campo} é obrigatório. Tente novamente.")


def input_email() -> str:
    """Solicita e valida (básico) um e-mail."""
    while True:
        email = input("  E-mail: ").strip().lower()
        if "@" in email and "." in email.split("@")[-1]:
            return email
        print("  ⚠  E-mail inválido. Tente novamente.")


def input_inteiro(campo: str) -> int:
    """Solicita um número inteiro até que o usuário informe um valor válido."""
    while True:
        valor = input(f"  {campo}: ").strip()
        if valor.isdigit():
            return int(valor)
        print(f"  ⚠  Digite um número inteiro válido.")


def pausar():
    input("\n  Pressione ENTER para continuar...")
