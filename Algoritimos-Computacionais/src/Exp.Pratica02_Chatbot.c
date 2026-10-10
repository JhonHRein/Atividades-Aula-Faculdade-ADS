#include <stdio.h>

int main() {
    int opcao = -1;
    
    // Contadores para estatisticas de acesso
    int c1 = 0, c2 = 0, c3 = 0, c4 = 0;

    printf("--- CHATBOT DE ATENDIMENTO - FAQ DA LOJA ---\n");

    while (opcao != 0) {
        // Exibicao das perguntas frequentes
        printf("\nMENU DE ATENDIMENTO:\n");
        printf("1 - Qual o horario de funcionamento?\n");
        printf("2 - Quais as formas de pagamento aceitas?\n");
        printf("3 - Como funciona a politica de trocas e devolucoes?\n");
        printf("4 - Falar com atendente humano (Duvidas complexas)\n");
        printf("5 - Ver quantidade de acessos por opcao\n");
        printf("0 - Sair\n");
        printf("Escolha uma opcao: ");
        scanf("%d", &opcao);

        // Estrutura de decisao com as respostas do FAQ
        if (opcao == 1) {
            printf("\n[RESPOSTA]: Funcionamos de segunda a sexta, das 08h as 18h.\n");
            c1 = c1 + 1;
        } else if (opcao == 2) {
            printf("\n[RESPOSTA]: Aceitamos Pix, cartao de credito (ate 6x) e boleto bancario.\n");
            c2 = c2 + 1;
        } else if (opcao == 3) {
            printf("\n[RESPOSTA]: Trocas podem ser feitas em ate 30 dias com a nota fiscal do produto.\n");
            c3 = c3 + 1;
        } else if (opcao == 4) {
            // Requisito Bonus: Redirecionamento para atendimento humano
            printf("\n[ATENDIMENTO HUMANO]: Para questoes complexas, fale conosco via WhatsApp: (11) 99999-9999 ou e-mail: contato@loja.com\n");
            c4 = c4 + 1;
        } else if (opcao == 5) {
            printf("\n--- ESTATISTICAS DE ACESSOS ---\n");
            printf("Acessos - Horario: %d\n", c1);
            printf("Acessos - Pagamento: %d\n", c2);
            printf("Acessos - Trocas: %d\n", c3);
            printf("Acessos - Atendente Humano: %d\n", c4);
        } else if (opcao == 0) {
            printf("\nAtendimento encerrado. Obrigado por entrar em contato!\n");
        } else {
            printf("\nOpcao invalida! Digite um numero do menu.\n");
        }
    }

    return 0;
}