#include <stdio.h>

int main() {
    // Vetor com os precos de 10 produtos de supermercado
    float precos[10];
    int i, j;
    float temp;

    printf("Sistema de Ordenacao de Precos de Produtos\n\n");

    // Leitura dos 10 precos
    for (i = 0; i < 10; i++) {
        printf("Digite o preco do produto %d (use ponto, ex: 10.50): R$ ", i + 1);
        scanf("%f", &precos[i]);
    }

    // Exibicao dos dados originais
    printf("\n--- PRECOS ORIGINAIS ---\n");
    for (i = 0; i < 10; i++) {
        printf("R$ %.2f  ", precos[i]);
    }
    printf("\n");

    // Ordenacao Bubble Sort - Ordem Crescente
    for (i = 0; i < 10 - 1; i++) {
        for (j = 0; j < 10 - 1 - i; j++) {
            if (precos[j] > precos[j + 1]) {
                // Troca os elementos de posicao
                temp = precos[j];
                precos[j] = precos[j + 1];
                precos[j + 1] = temp;
            }
        }
    }

    // Exibicao na ordem crescente
    printf("\n--- PRECOS EM ORDEM CRESCENTE ---\n");
    for (i = 0; i < 10; i++) {
        printf("R$ %.2f  ", precos[i]);
    }
    printf("\n");

    // Ordenacao Bubble Sort - Ordem Decrescente
    for (i = 0; i < 10 - 1; i++) {
        for (j = 0; j < 10 - 1 - i; j++) {
            if (precos[j] < precos[j + 1]) {
                // Troca os elementos de posicao
                temp = precos[j];
                precos[j] = precos[j + 1];
                precos[j + 1] = temp;
            }
        }
    }

    // Exibicao na ordem decrescente
    printf("\n--- PRECOS EM ORDEM DECRESCENTE ---\n");
    for (i = 0; i < 10; i++) {
        printf("R$ %.2f  ", precos[i]);
    }
    printf("\n");

    return 0;
}