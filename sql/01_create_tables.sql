CREATE DATABASE IF NOT EXISTS clinica_db;
USE clinica_db;

CREATE TABLE IF NOT EXISTS medico (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    crm VARCHAR(20) UNIQUE NOT NULL,
    especialidade VARCHAR(50) NOT NULL,
    email VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS paciente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf VARCHAR(14) UNIQUE NOT NULL,
    email VARCHAR(100),
    telefone VARCHAR(20),
    data_nascimento DATE
);

CREATE TABLE IF NOT EXISTS agendamento (
    id INT AUTO_INCREMENT PRIMARY KEY,
    paciente_id INT NOT NULL,
    medico_id INT NOT NULL,
    data_hora DATETIME NOT NULL,
    status ENUM('RESERVADO', 'CONFIRMADO', 'CANCELADO') DEFAULT 'RESERVADO',
    data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (paciente_id) REFERENCES paciente(id) ON DELETE CASCADE,
    FOREIGN KEY (medico_id) REFERENCES medico(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS estabelecimento_cnes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cnes_codigo VARCHAR(20),
    nome_fantasia VARCHAR(200),
    tipo_estabelecimento VARCHAR(100),
    uf CHAR(2),
    municipio VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS profissional_cnes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    estabelecimento_cnes_id INT,
    nome VARCHAR(200),
    cbo VARCHAR(100),
    carga_horaria INT,
    FOREIGN KEY (estabelecimento_cnes_id) REFERENCES estabelecimento_cnes(id) ON DELETE SET NULL
);
