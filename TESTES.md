# Roteiro de Testes — API de Chamados

Este documento descreve os cenários de teste funcional para validar o ciclo completo (CRUD) da **API de Chamados** (`ADS0021`), com base na especificação Swagger (`apispec_1.json`) e na implementação em Flask (`code_documentado.py`).

- **URL Base (padrão Flask):** `http://127.0.0.1:5000`
- **Content-Type:** `application/json`

> **Nota de Implementação:** Conforme observado no código-fonte (`code_documentado.py`), nas respostas de criação (`POST`), atualização (`PUT`) e erro 404 dessas rotas, a chave de mensagem retornada pela API possui a grafia `"mensage"`, enquanto na consulta por ID (`GET /chamados/{id}`) a chave utilizada é `"mensagem"`. Os resultados esperados abaixo refletem exatamente o comportamento real da aplicação.

---

## Tabela Resumo dos Cenários

| Passo | Teste | Método / Endpoint | Status Esperado |
| :--- | :--- | :--- | :---: |
| **1** | Listar sem registros | `GET /chamados` | `200` |
| **2** | Cadastrar dois chamados diferentes | `POST /chamados` (2x) | `201` |
| **3** | Listar os chamados | `GET /chamados` | `200` |
| **4** | Consultar cada chamado pelo ID | `GET /chamados/1` e `GET /chamados/2` | `200` |
| **5** | Atualizar o primeiro chamado | `PUT /chamados/1` | `200` |
| **6** | Consultar os dois chamados novamente | `GET /chamados/1` e `GET /chamados/2` | `200` |
| **7** | Excluir o primeiro chamado | `DELETE /chamados/1` | `204` |
| **8** | Consultar o chamado excluído | `GET /chamados/1` | `404` |
| **9** | Listar novamente | `GET /chamados` | `200` |
| **10** | Atualizar e excluir um ID inexistente | `PUT /chamados/999` e `DELETE /chamados/999` | `404` |

---

## Detalhamento dos Passos de Teste

### Passo 1 — Listar sem registros
Verifica se a lista em memória inicia vazia assim que a aplicação é executada.

- **Requisição:** `GET /chamados`
- **Corpo (Body):** *Nenhum*
- **Status HTTP Esperado:** `200 OK`
- **Resultado Esperado:**
```json
[]
```

---

### Passo 2 — Cadastrar dois chamados diferentes
Cria dois registros distintos. A API deve gerar IDs sequenciais (`1` e `2`) e definir automaticamente `"status": "aberto"`.

#### 2.1. Cadastro do Primeiro Chamado
- **Requisição:** `POST /chamados`
- **Corpo (Body):**
```json
{
  "titulo": "Problema ao acessar o sistema",
  "descricao": "O usuário não consegue realizar o login.",
  "solicitante": "Maria Silva",
  "prioridade": "alta"
}
```
- **Status HTTP Esperado:** `201 Created`
- **Resultado Esperado:**
```json
{
  "mensage": "Chamado criado",
  "chamado": {
    "id": 1,
    "titulo": "Problema ao acessar o sistema",
    "descricao": "O usuário não consegue realizar o login.",
    "solicitante": "Maria Silva",
    "prioridade": "alta",
    "status": "aberto"
  }
}
```

#### 2.2. Cadastro do Segundo Chamado
- **Requisição:** `POST /chamados`
- **Corpo (Body):**
```json
{
  "titulo": "Impressora sem rede",
  "descricao": "A impressora do 2º andar não responde aos envios.",
  "solicitante": "João Santos",
  "prioridade": "baixa"
}
```
- **Status HTTP Esperado:** `201 Created`
- **Resultado Esperado:**
```json
{
  "mensage": "Chamado criado",
  "chamado": {
    "id": 2,
    "titulo": "Impressora sem rede",
    "descricao": "A impressora do 2º andar não responde aos envios.",
    "solicitante": "João Santos",
    "prioridade": "baixa",
    "status": "aberto"
  }
}
```

---

### Passo 3 — Listar os chamados
Confirma que ambos os registros foram armazenados na lista em memória.

- **Requisição:** `GET /chamados`
- **Corpo (Body):** *Nenhum*
- **Status HTTP Esperado:** `200 OK`
- **Resultado Esperado:**
```json
[
  {
    "id": 1,
    "titulo": "Problema ao acessar o sistema",
    "descricao": "O usuário não consegue realizar o login.",
    "solicitante": "Maria Silva",
    "prioridade": "alta",
    "status": "aberto"
  },
  {
    "id": 2,
    "titulo": "Impressora sem rede",
    "descricao": "A impressora do 2º andar não responde aos envios.",
    "solicitante": "João Santos",
    "prioridade": "baixa",
    "status": "aberto"
  }
]
```

---

### Passo 4 — Consultar cada chamado pelo ID
Valida a busca individual pelos identificadores gerados no Passo 2.

#### 4.1. Consultar Chamado ID 1
- **Requisição:** `GET /chamados/1`
- **Status HTTP Esperado:** `200 OK`
- **Resultado Esperado:**
```json
{
  "id": 1,
  "titulo": "Problema ao acessar o sistema",
  "descricao": "O usuário não consegue realizar o login.",
  "solicitante": "Maria Silva",
  "prioridade": "alta",
  "status": "aberto"
}
```

#### 4.2. Consultar Chamado ID 2
- **Requisição:** `GET /chamados/2`
- **Status HTTP Esperado:** `200 OK`
- **Resultado Esperado:**
```json
{
  "id": 2,
  "titulo": "Impressora sem rede",
  "descricao": "A impressora do 2º andar não responde aos envios.",
  "solicitante": "João Santos",
  "prioridade": "baixa",
  "status": "aberto"
}
```

---

### Passo 5 — Atualizar o primeiro chamado
Substitui os dados do chamado `1` enviando todos os campos obrigatórios (incluindo `status`). O ID `1` deve ser mantido.

- **Requisição:** `PUT /chamados/1`
- **Corpo (Body):**
```json
{
  "titulo": "Falha na conexão",
  "descricao": "A conexão com o servidor é interrompida.",
  "solicitante": "Maria Silva",
  "prioridade": "média",
  "status": "em andamento"
}
```
- **Status HTTP Esperado:** `200 OK`
- **Resultado Esperado:**
```json
{
  "mensage": "Chamado editado",
  "chamado": {
    "id": 1,
    "titulo": "Falha na conexão",
    "descricao": "A conexão com o servidor é interrompida.",
    "solicitante": "Maria Silva",
    "prioridade": "média",
    "status": "em andamento"
  }
}
```

---

### Passo 6 — Consultar os dois chamados novamente
Garante que a atualização afetou exclusivamente o registro `1`, mantendo o registro `2` intacto.

#### 6.1. Consultar Chamado ID 1 (Atualizado)
- **Requisição:** `GET /chamados/1`
- **Status HTTP Esperado:** `200 OK`
- **Resultado Esperado:**
```json
{
  "id": 1,
  "titulo": "Falha na conexão",
  "descricao": "A conexão com o servidor é interrompida.",
  "solicitante": "Maria Silva",
  "prioridade": "média",
  "status": "em andamento"
}
```

#### 6.2. Consultar Chamado ID 2 (Preservado)
- **Requisição:** `GET /chamados/2`
- **Status HTTP Esperado:** `200 OK`
- **Resultado Esperado:**
```json
{
  "id": 2,
  "titulo": "Impressora sem rede",
  "descricao": "A impressora do 2º andar não responde aos envios.",
  "solicitante": "João Santos",
  "prioridade": "baixa",
  "status": "aberto"
}
```

---

### Passo 7 — Excluir o primeiro chamado
Remove permanentemente o registro `1` da lista em memória.

- **Requisição:** `DELETE /chamados/1`
- **Corpo (Body):** *Nenhum*
- **Status HTTP Esperado:** `204 No Content`
- **Resultado Esperado:** *Resposta vazia (sem corpo / 0 bytes).*

---

### Passo 8 — Consultar o chamado excluído
Verifica se a tentativa de buscar o registro removido retorna o erro `404` com a mensagem JSON esperada.

- **Requisição:** `GET /chamados/1`
- **Corpo (Body):** *Nenhum*
- **Status HTTP Esperado:** `404 Not Found`
- **Resultado Esperado:**
```json
{
  "mensagem": "Chamado não encontrado"
}
```

---

### Passo 9 — Listar novamente
Confirma que apenas o segundo chamado permanece ativo na coleção.

- **Requisição:** `GET /chamados`
- **Corpo (Body):** *Nenhum*
- **Status HTTP Esperado:** `200 OK`
- **Resultado Esperado:**
```json
[
  {
    "id": 2,
    "titulo": "Impressora sem rede",
    "descricao": "A impressora do 2º andar não responde aos envios.",
    "solicitante": "João Santos",
    "prioridade": "baixa",
    "status": "aberto"
  }
]
```

---

### Passo 10 — Atualizar e excluir um ID inexistente
Valida o tratamento de erro `404` ao tentar manipular um identificador inexistente (ex.: `999`) e confirma que os dados existentes não são afetados.

#### 10.1. Tentar Atualizar ID Inexistente
- **Requisição:** `PUT /chamados/999`
- **Corpo (Body):**
```json
{
  "titulo": "Teste inexistente",
  "descricao": "Tentativa de edição de ID inválido.",
  "solicitante": "Carlos Lima",
  "prioridade": "alta",
  "status": "aberto"
}
```
- **Status HTTP Esperado:** `404 Not Found`
- **Resultado Esperado:**
```json
{
  "mensage": "Chamado não encontrado"
}
```

#### 10.2. Tentar Excluir ID Inexistente
- **Requisição:** `DELETE /chamados/999`
- **Corpo (Body):** *Nenhum*
- **Status HTTP Esperado:** `404 Not Found`
- **Resultado Esperado:**
```json
{
  "mensage": "Chamado não encontrado"
}
```

#### 10.3. Verificação de Integridade (`GET /chamados`)
- **Requisição:** `GET /chamados`
- **Status HTTP Esperado:** `200 OK`
- **Resultado Esperado:** O chamado de `id: 2` continua inalterado na lista.