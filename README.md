# Sistema de Cadastro de Usuários

Sistema CRUD simples desenvolvido em Python com SQLite, estruturado no padrão MVC.

## 🚀 Como executar

```bash
# Acesse a pasta do projeto
cd sistema_usuarios

# Execute o sistema (não requer instalação de dependências)
python main.py
```

## 📁 Estrutura do projeto

```
sistema_usuarios/
├── main.py          → Ponto de entrada e loop principal
├── database.py      → Conexão e criação das tabelas SQLite
├── models.py        → Operações CRUD (lógica de dados)
├── views.py         → Interface com o usuário (menus, inputs, exibição)
├── controllers.py   → Regras de negócio e orquestração
└── README.md        → Este arquivo
```

> O arquivo `usuarios.db` é criado automaticamente na primeira execução.

## ✅ Funcionalidades

| Opção | Funcionalidade       |
|-------|----------------------|
| 1     | Cadastrar usuário    |
| 2     | Listar usuários      |
| 3     | Editar usuário       |
| 4     | Excluir usuário      |
| 5     | Buscar por ID        |
| 0     | Sair                 |

## 🛠 Tecnologias

- **Python 3.10+** — sem dependências externas
- **SQLite** — banco de dados embutido no Python (`sqlite3`)

## 🏗 Arquitetura (MVC)

- **Model** (`models.py`) — acessa o banco, executa os SQLs
- **View** (`views.py`) — cuida da interface: exibe dados e coleta inputs
- **Controller** (`controllers.py`) — orquestra a lógica entre Model e View
