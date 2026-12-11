# API de Chamados

API REST desenvolvida com **Flask**, **Flasgger (Swagger)** e **SQLite** para gerenciamento de chamados, elaborada no contexto da disciplina de Programação para Web (ADS0021) do curso de ADS da UFCA.

## Autor

* **Estudante:** Lucas do Nascimento Souza (2023011395)

## Requisitos

* **Python 3.14+** (conforme configurado no `pyproject.toml`)
* **`uv`** instalado para gerenciamento de ambiente virtual e dependências
* Arquivo `apidocs/apispec_1.json` presente no repositório (carregado na inicialização da aplicação)

## Passo a passo após clonar o repositório

### 1. Criar o arquivo `schema.sql` manualmente

O comando `init-db` lê o arquivo `schema.sql` localizado no mesmo diretório de `database.py`. Antes de inicializar o banco de dados, crie manualmente o arquivo `schema.sql` na raiz do projeto com o seguinte conteúdo:

```sql
CREATE TABLE IF NOT EXISTS chamados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    descricao TEXT NOT NULL,
    solicitante TEXT NOT NULL,
    prioridade TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'aberto'
);
```

### 2. Instalar as dependências com `uv`

Na raiz do projeto, crie o ambiente virtual e instale as dependências exatamente conforme definidas no `uv.lock`:

```bash
uv venv
uv sync --locked
```

*(Opcional)* Caso deseje ativar o ambiente virtual manualmente no terminal:

* **Linux / macOS:**
  ```bash
  source .venv/bin/activate
  ```
* **Windows (PowerShell):**
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
* **Windows (CMD):**
  ```cmd
  .venv\Scripts\activate.bat
  ```

### 3. Inicializar o banco de dados

Execute o comando CLI registrado em `database.py` para criar o arquivo SQLite (`instance/chamados.sqlite`) e suas tabelas:

```bash
uv run flask --app app init-db
```

### 4. Iniciar a API

Com o banco inicializado, inicie o servidor local do Flask:

```bash
uv run flask --app app run
```

*(Caso tenha ativado o `.venv` manualmente, você também pode executar apenas `flask --app app run`.)*

Por padrão, a aplicação será iniciada em: `http://127.0.0.1:5000`

## Documentação Swagger

A interface interativa da documentação (Flasgger) pode ser acessada pelo navegador em:

* **Swagger UI:** `http://127.0.0.1:5000/apidocs/`

## Endpoints disponíveis

* `GET /` — Verifica se a API está em funcionamento.
* `GET /chamados` — Lista todos os chamados cadastrados.
* `GET /chamados/<int:chamado_id>` — Consulta um chamado específico pelo `id`.
* `POST /chamados` — Cadastra um novo chamado.
* `PUT /chamados/<int:chamado_id>` — Atualiza os dados de um chamado existente pelo `id`.
* `DELETE /chamados/<int:chamado_id>` — Remove um chamado pelo `id`.

## Exemplos de JSON

### Cadastro (`POST /chamados`)

O `id` é gerado automaticamente e o `status` recebe o valor padrão `'aberto'` no banco de dados:

```json
{
  "titulo": "Problema ao acessar o sistema",
  "descricao": "O usuário não consegue realizar o login.",
  "solicitante": "Maria Silva",
  "prioridade": "alta"
}
```

### Atualização (`PUT /chamados/<int:chamado_id>`)

Informe o ID do chamado na URL (ex.: `/chamados/1`) e envie os dados no corpo da requisição:

```json
{
  "titulo": "Falha na conexão",
  "descricao": "A conexão com o servidor é interrompida.",
  "solicitante": "Maria Silva",
  "prioridade": "média",
  "status": "em andamento"
}
```