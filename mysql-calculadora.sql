-- Criar o banco de dados
CREATE DATABASE IF NOT EXISTS calculadora_python;
USE calculadora_python;

-- Criar a tabela HISTÓRICO
CREATE TABLE IF NOT EXISTS historico (
    id INT AUTO_INCREMENT PRIMARY KEY,
    data_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
    conta VARCHAR(100) NOT NULL,
    resultado DECIMAL(15,4) NOT NULL,
    operacao VARCHAR(10)
);

select * from historico;