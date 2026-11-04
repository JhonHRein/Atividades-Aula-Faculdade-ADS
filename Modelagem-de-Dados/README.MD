📦 Projeto 4: Gestão de Banco de Dados Relacional — Loja LeBlanc
Documentação técnica oficial do sistema de controle de estoque e mercadorias da Loja LeBlanc, desenvolvida para a conclusão da disciplina de Modelagem de Banco de Dados e SQL (ADS).

📌 Descrição do Mini-mundo
O sistema da Loja LeBlanc foi concebido para gerenciar de forma integrada o fluxo de mercadorias, fornecedores, categorias e auditorias de estoque. O modelo relacional normalizado assegura a rastreabilidade completa das operações e a integridade estrita dos dados corporativos.

🗄️ Estrutura do Modelo Lógico
O esquema de banco de dados loja_leblanc é composto pelas seguintes tabelas principais:

categorias: Organiza os produtos por classificações setoriais.

fornecedor: Mantém o cadastro dos parceiros comerciais e fabricantes.

produto: Contém o inventário de itens, vinculados a categorias e fornecedores (FKs).

auditor: Registra os responsáveis pela fiscalização e controle interno.

movimentacao_estoque: Registra o histórico cronológico de entradas e saídas de itens, associando produtos e auditores (FKs).

⚙️ Pré-requisitos e Configuração do Ambiente
SGBD: MySQL Server (versão 8.0 ou superior).

Ambiente de Desenvolvimento: Visual Studio Code (VS Code) equipado com a extensão de gestão MySQL (ex: MySQL / SQLTools).

Conexão: Servidor local ativo na porta padrão 3306 com privilégios de execução.

🚀 Ordem Recomendada de Execução dos Scripts
Para a correta replicação e teste da base de dados, execute os blocos de scripts SQL na seguinte ordem hierárquica:

Criação do Esquema e Estrutura (DDL):

Executar o script de criação do banco de dados loja_leblanc e das tabelas estruturais (categorias, fornecedor, produto, auditor, movimentacao_estoque), garantindo o mapeamento correto das chaves primárias e estrangeiras.

Povoamento Inicial (INSERT - DML):

Inserir os dados base nas tabelas independentes (categorias, fornecedor, auditor).

Inserir os registros nas tabelas dependentes de nível hierárquico (produto e movimentacao_estoque).

Consultas Exploratórias (SELECT):

Executar as consultas relacionais utilizando INNER JOIN, WHERE, ORDER BY e LIMIT para a extração de relatórios consolidados de estoque e movimentações.

Modificações e Tratamento de Integridade (UPDATE & DELETE):

Aplicar atualizações condicionais seguras (UPDATE ... WHERE ...).

Executar exclusões controladas respeitando as restrições de chaves estrangeiras para evitar registros órfãos ou falhas de integridade referencial.