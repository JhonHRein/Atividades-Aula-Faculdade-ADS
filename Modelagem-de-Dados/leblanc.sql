CREATE DATABASE IF NOT EXISTS loja_leblanc;

USE loja_leblanc;
create Table categorias (
    id_categoria INT AUTO_INCREMENT PRIMARY key,
    nome VARCHAR(100) not null,
    descricao TEXT
);
CREATE TABLE fornecedor (
    id_fornecedor INT AUTO_INCREMENT PRIMARY KEY,
    razao_social VARCHAR(150) NOT NULL,
    cnpj VARCHAR(20) UNIQUE NOT NULL
);

CREATE Table produto (
    id_produto INT AUTO_INCREMENT PRIMARY KEY,
    sku VARCHAR(50) unique null,
    nome VARCHAR(150) NOT NULL,
    preco DECIMAL(10,2) NOT NULL,
    quantidade_estoque INT NOT NULL,
    id_categoria INT,
    id_fornecedor INT,
    CONSTRAINT fk_produto_categoria FOREIGN KEY (id_categoria) REFERENCES categorias(id_categoria),
    CONSTRAINT fk_produto_fornecedor FOREIGN KEY (id_fornecedor) REFERENCES fornecedor(id_fornecedor)
);
create table auditor (
    id_auditor int AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(150) not NULL,
    cpf VARCHAR(14) UNIQUE not NULL
);
CREATE Table movimentacao_estoque (
    id_movimentacao INT AUTO_INCREMENT PRIMARY KEY,
    tipo VARCHAR(10) NOT NULL,
    quantidade INT not null,
    data_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
    id_produto INT,
    id_auditor INT,
    CONSTRAINT fk_mov_produto FOREIGN KEY (id_produto) REFERENCES produto(id_produto),
    CONSTRAINT fk_mov_auditor FOREIGN KEY (id_auditor) REFERENCES auditor(id_auditor)

);

USE loja_leblanc;

INSERT INTO categorias (nome, descricao) VALUES
('Eletrônicos', 'Dispositivos eletrônicos e acessórios de informática'),
('Vestuário', 'Peças de vestuário e confecções em geral'),
('Alimentos', 'Produtos alimentícios não perecíveis');


INSERT INTO fornecedor (razao_social, cnpj) VALUES
('Tech Distribuidora Ltda', '12.345.678/0001-90'),
('Confecções Leblanc S/A', '98.765.432/0001-12'),
('Global Alimentos EIRELI', '45.678.901/0002-33');

INSERT INTO auditor (nome, cpf) VALUES
('Carlos Silva', '111.222.333-44'),
('Ana Souza', '555.666.777-88');

-- Inserindo Produtos (Depende de 'categorias' e 'fornecedor')
INSERT INTO produto (sku, nome, preco, quantidade_estoque, id_categoria, id_fornecedor) VALUES
('ELEC-001', 'Smartphone X', 1500.00, 50, 1, 1),
('ELEC-002', 'Mouse Gamer RGB', 120.00, 150, 1, 1),
('VEST-001', 'Camisa Polo Básica', 89.90, 80, 2, 2),
('ALIM-001', 'Café Gourmet 500g', 25.50, 200, 3, 3);

-- Inserindo Movimentações de Estoque (Depende de 'produto' e 'auditor')
INSERT INTO movimentacao_estoque (tipo, quantidade, id_produto, id_auditor) VALUES
('entrada', 50, 1, 1),
('entrada', 150, 2, 1),
('saida', 10, 1, 2),
('entrada', 80, 3, 2);



USE loja_leblanc;


SELECT 
    p.sku AS Codigo_SKU,
    p.nome AS Produto,
    p.preco AS Preco,
    p.quantidade_estoque AS Estoque,
    c.nome AS Categoria,
    f.razao_social AS Fornecedor
FROM produto p
INNER JOIN categorias c ON p.id_categoria = c.id_categoria
INNER JOIN fornecedor f ON p.id_fornecedor = f.id_fornecedor
ORDER BY p.preco DESC
LIMIT 3;

-- Consulta 2: Relatório detalhado das movimentações de estoque registradas, 
SELECT 
    m.id_movimentacao AS ID_Movimento,
    m.tipo AS Tipo_Movimentação,
    m.quantidade AS Qtd_Movimentada,
    m.data_hora AS Data_Hora,
    p.nome AS Produto_Afetado,
    a.nome AS Auditor_Responsavel
FROM movimentacao_estoque m
INNER JOIN produto p ON m.id_produto = p.id_produto
INNER JOIN auditor a ON m.id_auditor = a.id_auditor
WHERE m.tipo = 'entrada'
ORDER BY m.data_hora ASC;

-- Consulta 3: Relação consolidada de produtos agrupados por categoria, 
SELECT 
    p.nome AS Produto,
    p.preco AS Preco_Unitario,
    c.nome AS Categoria
FROM produto p
INNER JOIN categorias c ON p.id_categoria = c.id_categoria
WHERE p.preco > 50.00
ORDER BY p.nome ASC;

USE loja_leblanc;

-- Atualização 1: Reajusta o preço unitário do produto com SKU 'ELEC-002' (Mouse Gamer RGB)
UPDATE produto 
SET preco = 135.00 
WHERE sku = 'ELEC-002';

-- Atualização 2: Atualiza a descrição de uma categoria específica utilizando o ID
UPDATE categorias 
SET descricao = 'Dispositivos eletrônicos, periféricos e acessórios de informática avançada' 
WHERE id_categoria = 1;

-- Atualização 3: Atualiza a quantidade em estoque do produto 'VEST-001' após um lote de conferência
UPDATE produto 
SET quantidade_estoque = 95 
WHERE sku = 'VEST-001';

USE loja_leblanc;

-- Exclusão 1: Remove um registro específico de movimentação de estoque com base no seu ID exato
DELETE FROM movimentacao_estoque 
WHERE id_movimentacao = 4;

-- Exclusão 2: Remove um auditor específico que não possui mais vínculos ativos na base de dados
DELETE FROM auditor 
WHERE cpf = '555.666.777-88';

-- Exclusão 3: Remove um produto cadastrado incorretamente utilizando o seu SKU como filtro de segurança
DELETE FROM produto 
WHERE sku = 'ALIM-001';