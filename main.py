"""
main.py — Ponto de entrada do Sistema de Cadastro de Usuários
=====================================================================
Arquitetura MVC simplificada:

    main.py          → Inicialização e loop principal
    database.py      → Conexão e criação do banco SQLite
    models.py        → Operações CRUD (Create/Read/Update/Delete)
    views.py         → Interface com o usuário (entrada/exibição)
    controllers.py   → Regras de negócio e orquestração

Banco de dados: SQLite (arquivo 'usuarios.db' criado automaticamente)
=====================================================================
"""

import sys
import views
import controllers
from database import criar_tabelas


def main():
    # Garante que as tabelas existam antes de qualquer operação
    criar_tabelas()

    opcoes = {
        "1": controllers.cadastrar,
        "2": controllers.listar,
        "3": controllers.editar,
        "4": controllers.excluir,
        "5": controllers.buscar_por_id,
    }

    while True:
        views.limpar_tela()
        opcao = views.menu_principal()

        if opcao == "0":
            print("\n  Até logo! 👋\n")
            sys.exit(0)

        acao = opcoes.get(opcao)
        if acao:
            views.limpar_tela()
            acao()
        else:
            print("\n  ⚠  Opção inválida. Tente novamente.")
            views.pausar()


if __name__ == "__main__":
    main()
