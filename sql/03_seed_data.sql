USE clinica_db;

INSERT INTO medico (nome, crm, especialidade, email) VALUES
('Dr. Carlos Silva', 'CRM-RN-1234', 'Cardiologia', 'carlos.silva@email.com'),
('Dra. Ana Oliveira', 'CRM-RN-5678', 'Dermatologia', 'ana.oliveira@email.com'),
('Dr. Pedro Santos', 'CRM-RN-9012', 'Ortopedia', 'pedro.santos@email.com'),
('Dra. Maria Costa', 'CRM-RN-3456', 'Pediatria', 'maria.costa@email.com'),
('Dr. João Ferreira', 'CRM-RN-7890', 'Clínica Geral', 'joao.ferreira@email.com');

INSERT INTO paciente (nome, cpf, email, telefone, data_nascimento) VALUES
('Lucas Almeida', '123.456.789-00', 'lucas@email.com', '(84) 99999-0001', '1990-05-15'),
('Fernanda Lima', '234.567.890-11', 'fernanda@email.com', '(84) 99999-0002', '1985-08-22'),
('Roberto Souza', '345.678.901-22', 'roberto@email.com', '(84) 99999-0003', '1978-12-03'),
('Juliana Martins', '456.789.012-33', 'juliana@email.com', '(84) 99999-0004', '1995-03-10'),
('André Pereira', '567.890.123-44', 'andre@email.com', '(84) 99999-0005', '2000-07-28');

INSERT INTO agendamento (paciente_id, medico_id, data_hora, status) VALUES
(1, 1, '2025-06-02 09:00:00', 'CONFIRMADO'),
(2, 2, '2025-06-02 10:00:00', 'RESERVADO'),
(3, 3, '2025-06-03 14:00:00', 'RESERVADO'),
(4, 4, '2025-06-03 15:00:00', 'CONFIRMADO'),
(5, 5, '2025-06-04 08:00:00', 'CANCELADO');

INSERT INTO estabelecimento_cnes (cnes_codigo, nome_fantasia, tipo_estabelecimento, uf, municipio) VALUES
('0000001', 'Clínica Saúde Total', 'Clínica Especializada', 'RN', 'Natal'),
('0000002', 'Hospital Central', 'Hospital Geral', 'RN', 'Natal'),
('0000003', 'UBS Cidade Nova', 'Posto de Saúde', 'RN', 'Parnamirim'),
('0000004', 'Consultório Dr. Silva', 'Consultório Isolado', 'RN', 'Natal'),
('0000005', 'Clínica Bem Estar', 'Clínica Especializada', 'RN', 'Mossoró');

INSERT INTO profissional_cnes (estabelecimento_cnes_id, nome, cbo, carga_horaria) VALUES
(1, 'Dr. Marcos Vieira', 'Médico Cardiologista', 40),
(1, 'Dra. Paula Ramos', 'Médico Dermatologista', 20),
(2, 'Dr. Ricardo Lopes', 'Médico Cirurgião', 40),
(2, 'Dra. Camila Nunes', 'Médico Pediatra', 30),
(3, 'Dr. Felipe Araújo', 'Médico Clínico Geral', 40),
(4, 'Dr. Carlos Silva', 'Médico Cardiologista', 20),
(5, 'Dra. Letícia Barros', 'Médico Ortopedista', 30);
