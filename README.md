# Raízes do Nordeste

API backend desenvolvida com **FastAPI**, **SQLAlchemy** e **SQLite** para gestão de produtos, unidades, estoque, pedidos, pagamentos e usuários.

## Estrutura do Projeto

```text
raizes-do-nordeste/
├── app/
│   ├── core/          # Configurações gerais e banco de dados
│   ├── models/        # Modelos ORM (SQLAlchemy)
│   ├── routers/       # Rotas da API (produtos, unidade, estoque, pedidos, pagamentos, usuarios)
│   ├── schemas/       # Schemas de validação e resposta (Pydantic V2)
│   ├── services/      # Regras de negócio
│   ├── __init__.py
│   └── main.py        # Ponto de entrada da aplicação FastAPI
├── docs/              # Documentação adicional do projeto
├── test_api.py        # Testes automatizados da API (pytest)
├── requirements.txt   # Dependências do projeto
└── README.md
```

## Como Executar o Projeto

### 1. Ambiente virtual e dependências
Na raiz do projeto, crie e ative o ambiente virtual (caso ainda não esteja ativo) e instale as dependências:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Para rodar os testes automatizados localmente, garanta também a instalação do `pytest` e do `httpx`:

```bash
pip install pytest httpx
```

### 2. Subir a API
Com o ambiente virtual ativo na raiz do projeto, inicie o servidor com o Uvicorn:

```bash
uvicorn app.main:app --reload
```

A documentação interativa (Swagger UI) ficará disponível em `http://127.0.0.1:8000/docs`.

## Testes Automatizados

Execute a suíte de testes na raiz do projeto com:

```bash
pytest -v
```

Cobertura atual em `test_api.py`:
- Validação de payload inválido em `/pedidos/` (retorno `422`);
- Tentativa de pagamento para pedido inexistente em `/pagamentos/` (retorno `404`).
## Links e Configuração Adicional

- **Repositório público:** https://github.com/pamiemelo/raizesdonordesteprojeto
- **Variáveis de ambiente:** copie `.env.example` para `.env` caso queira sobrescrever parâmetros locais (o projeto roda com SQLite por padrão).
- **Banco de dados:** o arquivo SQLite é criado automaticamente pelo SQLAlchemy/ORM na inicialização da aplicação, sem necessidade de *seed* manual prévio.
- **Coleção de API (Postman/Insomnia):** adicione aqui o caminho do arquivo `.json` exportado quando ele estiver pronto e siga a ordem de autenticação, cadastros base, pedidos/estoque e pagamento *mock*.

- **Coleção de testes da API:** disponível em `postman/raizes-do-nordeste.postman_collection.json` (10 cenários positivos e negativos; ajuste prefixos/payloads conforme o `/docs` antes de executar).
