# Python Pro Task Manager

Aplicacao web desenvolvida com Flask para o curso Python Pro. O projeto demonstra uma estrutura modular em Python, com rotas organizadas, servico reutilizavel para regras de negocio, persistencia de dados em SQLite, tratamento de erros, logging e interface web simples para gerenciamento de tarefas.

## Funcionalidades

- Cadastro de tarefas com titulo e descricao (persistente)
- Listagem de tarefas em tempo real
- Ordenacao de tarefas por data de criacao (mais recentes primeiro)
- Marcacao de tarefa como concluida ou reaberta
- Exclusao de tarefas
- Feedback visual com mensagens de sucesso e erro
- Paginas personalizadas para erros 404 e 500
- Rastreamento de datas de criacao e atualizacao

## Tecnologias

- Python 3.9+
- Flask 3.1.0
- Flask-SQLAlchemy 3.1.1 (ORM + persistencia em SQLite)
- SQLite 3 (banco de dados)

## Estrutura do projeto

```text
.
|-- app
|   |-- __init__.py          # App Factory e configuracao SQLAlchemy
|   |-- errors.py            # Error handlers customizados
|   |-- models.py            # Modelo de dados (Task)
|   |-- routes.py            # Rotas Flask
|   |-- services
|   |   `-- tasks.py         # Logica de negocio com operacoes BD
|   |-- static
|   |   `-- css
|   |       `-- styles.css
|   `-- templates
|       |-- 404.html
|       |-- 500.html
|       |-- base.html
|       `-- index.html
|-- tasks.db                 # Arquivo banco de dados SQLite (auto-criado)
|-- requirements.txt
|-- README.md
`-- run.py
```

## Como instalar as dependencias

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Como executar o projeto

```bash
python run.py
```

A aplicacao estara disponivel em `http://localhost:5000`

## Como usar

1. **Criar tarefa**: Preencha o formulario com titulo (obrigatorio) e descricao (opcional) e clique em "Adicionar tarefa"
2. **Concluir tarefa**: Clique no botao "Concluir" para marcar uma tarefa como feita (ela ficara com risca)
3. **Reabrir tarefa**: Se ja foi concluida, clique em "Reabrir" para desmarcar
4. **Excluir tarefa**: Clique em "Excluir" para remover uma tarefa

## Banco de dados

O projeto usa SQLite para persistencia de dados. O arquivo `tasks.db` e criado automaticamente na primeira execucao.

### Schema da tabela `tasks`

| Campo      | Tipo      | Restricoes        |
|------------|-----------|-------------------|
| id         | Integer   | PK, AutoIncrement |
| title      | String    | NOT NULL          |
| description| String    | Nullable          |
| done       | Boolean   | NOT NULL, Default=False |
| created_at | DateTime  | NOT NULL, Default=Now |
| updated_at | DateTime  | NOT NULL, Default=Now |

## Validacoes

- Titulo obrigatorio com minimo de 3 caracteres
- Descricao limitada a 240 caracteres
- Titulo limitado a 80 caracteres

## Logging

A aplicacao registra eventos importantes:
- Inicializacao da app e banco de dados
- Criacao de tarefas
- Alteracao de status
- Exclusao de tarefas
- Erros e advertencias

## Proximas melhorias

- [ ] Adicionar filtros (ativas, concluidas, todas)
- [ ] Implementar busca por titulo
- [ ] Adicionar prioridades ou categorias
- [ ] AJAX para operacoes sem reload de pagina
- [ ] Autenticacao e multiplos usuarios
- [ ] API REST JSON
- [ ] Testes automatizados (pytest)
- [ ] Paginacao para muitas tarefas
- [ ] Melhorias de interface e responsividade
- [ ] Docker para deployment

## Como executar a aplicacao

```bash
python run.py
```

Depois, acesse `http://127.0.0.1:5000` no navegador.

## Exemplo de uso

1. Preencha o formulario com o titulo e a descricao da tarefa.
2. Clique em **Adicionar tarefa**.
3. Use **Concluir** para alterar o status da tarefa.
4. Use **Excluir** para remover a tarefa da lista.

## Requisitos obrigatorios atendidos

- Uso de funcionalidades nativas do Flask, como `Blueprint`, `render_template`, `flash`, `redirect`, `url_for` e handlers de erro.
- Arquivo `requirements.txt` com dependencias do projeto.
- Arquivo `README.md` com descricao, instalacao, execucao e exemplos de uso.

## Melhorias futuras sugeridas

- Persistir tarefas em banco de dados com SQLAlchemy
- Adicionar testes automatizados com `pytest`
- Criar autenticacao de usuarios
- Incluir variaveis de ambiente com `python-dotenv`