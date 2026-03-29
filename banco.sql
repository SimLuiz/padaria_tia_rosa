
CREATE DATABASE IF NOT EXISTS padaria_tia_rosa
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE padaria_tia_rosa;

CREATE TABLE IF NOT EXISTS usuarios (
    id         INT           NOT NULL AUTO_INCREMENT,
    nome       VARCHAR(100)  NOT NULL,
    usuario    VARCHAR(50)   NOT NULL UNIQUE,
    senha_hash CHAR(64)      NOT NULL,         
    cargo      VARCHAR(50)   NOT NULL DEFAULT 'Funcionário',
    ativo      TINYINT(1)    NOT NULL DEFAULT 1,
    criado_em  DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id)
);



CREATE TABLE IF NOT EXISTS log_acessos (
    id         INT          NOT NULL AUTO_INCREMENT,
    usuario_id INT,                             
    usuario    VARCHAR(50)  NOT NULL,
    status     ENUM('SUCESSO', 'FALHA') NOT NULL,
    data_hora  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

INSERT INTO usuarios (nome, usuario, senha_hash, cargo) VALUES
    ('Rosa Oliveira', 'rosa',   SHA2('admin123',   256), 'Proprietária'),
    ('Carlos Souza',  'carlos', SHA2('gerente456', 256), 'Gerente'),
    ('Ana Lima',      'ana',    SHA2('func789',    256), 'Funcionária');
