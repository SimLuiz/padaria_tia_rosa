# 🥐 Padaria Tia Rosa — Sistema de Autenticação

Sistema de login desenvolvido em **Python + MySQL** para controle de acesso ao sistema administrativo da Padaria Tia Rosa.

---

## 📁 Estrutura do Projeto

```
padaria_tia_rosa/
├── banco.sql     # Script SQL para criar o banco, tabelas e usuários
├── database.py   # Conexão com MySQL e funções de autenticação
├── app.py        # Interface de terminal (executar este arquivo)
└── README.md     # Instruções
```

---

## ⚙️ Pré-requisitos

- Python 3.10 ou superior
- MySQL 8 instalado e rodando
- Biblioteca do conector MySQL para Python:

```bash
pip install mysql-connector-python
```

---

## 🚀 Passo a passo para rodar

### 1. Criar o banco de dados

Execute o script SQL no seu MySQL:

```bash
mysql -u root -p < banco.sql
```

Ou abra o arquivo `banco.sql` no **MySQL Workbench** e execute.

### 2. Configurar a conexão

Abra o arquivo `database.py` e ajuste a senha do MySQL:

```python
CONFIG = {
    "host":     "localhost",
    "port":     3306,
    "database": "padaria_tia_rosa",
    "user":     "root",
    "password": "SUA_SENHA_AQUI",
}
```

### 3. Executar o sistema

```bash
python app.py
```

---

## 👤 Usuários cadastrados

| Usuário  | Senha        | Cargo        |
|----------|-------------|--------------|
| rosa     | admin123    | Proprietária |
| carlos   | gerente456  | Gerente      |
| ana      | func789     | Funcionária  |

---

## 🔐 Segurança implementada

- **Hash SHA-256** — senhas nunca gravadas em texto puro
- **Log de acessos** — toda tentativa registrada com data/hora e status
- **Bloqueio por tentativas** — sistema encerra após 3 falhas
- **Usuários inativos** — campo `ativo` permite bloquear sem excluir
- **Senha oculta** — uso de `getpass` no terminal

---

## 🗄️ Estrutura do banco de dados (MySQL)

```sql
-- Usuários do sistema
CREATE TABLE usuarios (
    id         INT          AUTO_INCREMENT PRIMARY KEY,
    nome       VARCHAR(100) NOT NULL,
    usuario    VARCHAR(50)  NOT NULL UNIQUE,
    senha_hash CHAR(64)     NOT NULL,
    cargo      VARCHAR(50)  NOT NULL DEFAULT 'Funcionário',
    ativo      TINYINT(1)   NOT NULL DEFAULT 1,
    criado_em  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Histórico de acessos
CREATE TABLE log_acessos (
    id         INT          AUTO_INCREMENT PRIMARY KEY,
    usuario_id INT,
    usuario    VARCHAR(50)  NOT NULL,
    status     ENUM('SUCESSO','FALHA') NOT NULL,
    data_hora  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);
```

---

*Projeto acadêmico — Análise e Desenvolvimento de Sistemas (ADS)*
