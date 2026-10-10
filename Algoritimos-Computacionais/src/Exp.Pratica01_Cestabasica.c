Algoritmo "AnaliseDeCestaBásica"
// Disciplina   : [Fundamentos da Introdução à Programação e ao Pensamento Computacional]
// Professor   :
// Descrição   : Analise de variação de preços da cesta básica
// Autor(a)    : Jhon Herbert Rein
// Data atual  : 06/10/2026
Var

//Dados do produto - 01
nome1: caractere
preco_anterior1, preco_atual1, variacao1 : real
situacao1 : caractere

//Dados do produto - 02
nome2: caractere
preco_anterior2, preco_atual2, variacao2 : real
situacao2 : caractere

//Dados do produto - 03
nome3: caractere
preco_anterior3, preco_atual3, variacao3 : real
situacao3 : caractere

Inicio

escreval("-- Cadastro de Produto 1 --")
escreva("Digite o nome do produto 1: ")
leia(nome1)
escreva("Digite o preco anterior (R$): ")
leia(preco_anterior1)
escreva("Digite o preço atual (R$): ")
leia(preco_atual1)

variacao1 <- ((preco_atual1 - preco_anterior1) / preco_anterior1) * 100

se (variacao1 > 10) entao
      situacao1 <- "AUMENTO ABUSIVO"
senao
     se (variacao1 > 0) entao
         situacao1 <- "AUMENTO"
      senao
         se (variacao1 < 0) entao
            situacao1 <- "QUEDA"
         senao
            situacao1 <- "ESTAVEL"
         fimse
      fimse
fimse
escreval

escreval("--- Índice do produto 1 ---")
escreval("Produto: ", nome1)
escreval("Preco Anterior: R$ ", preco_anterior1)
escreval("Preco Atual: R$ ", preco_atual1)
escreval("Variacao: ", variacao1:2:2, "%")
escreval("Situacao: ", situacao1)
escreval

escreval("-- Cadastro de Produto 2 --")
escreva("Digite o nome do produto 2: ")
leia(nome2)
escreva("Digite o preco anterior (R$): ")
leia(preco_anterior2)
escreva("Digite o preço atual (R$): ")
leia(preco_atual2)

variacao2 <- ((preco_atual2 - preco_anterior2) / preco_anterior2) * 100

se (variacao2 > 10) entao
      situacao2 <- "AUMENTO ABUSIVO"
senao
     se (variacao2 > 0) entao
         situacao2 <- "AUMENTO"
      senao
         se (variacao2 < 0) entao
            situacao2 <- "QUEDA"
         senao
            situacao2 <- "ESTAVEL"
         fimse
      fimse
fimse
escreval

escreval("--- Índice do produto 2 ---")
escreval("Produto: ", nome2)
escreval("Preco Anterior: R$ ", preco_anterior2)
escreval("Preco Atual: R$ ", preco_atual2)
escreval("Variacao: ", variacao2:2:2, "%")
escreval("Situacao: ", situacao2)
escreval

escreval("-- Cadastro de Produto 3 --")
escreva("Digite o nome do produto 3: ")
leia(nome3)
escreva("Digite o preco anterior (R$): ")
leia(preco_anterior3)
escreva("Digite o preço atual (R$): ")
leia(preco_atual3)

variacao3 <- ((preco_atual3 - preco_anterior3) / preco_anterior3) * 100

se (variacao3 > 10) entao
      situacao3 <- "AUMENTO ABUSIVO"
senao
     se (variacao3 > 0) entao
         situacao3 <- "AUMENTO"
      senao
         se (variacao3 < 0) entao
            situacao3 <- "QUEDA"
         senao
            situacao3 <- "ESTAVEL"
         fimse
      fimse
fimse
escreval

escreval("--- Índice do produto 3 ---")
escreval("Produto: ", nome3)
escreval("Preco Anterior: R$ ", preco_anterior3)
escreval("Preco Atual: R$ ", preco_atual3)
escreval("Variacao: ", variacao3:2:2, "%")
escreval("Situacao: ", situacao3)

Fimalgoritmo