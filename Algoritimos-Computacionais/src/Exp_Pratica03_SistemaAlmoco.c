#include <stdio.h>

int main() {
    // Vetor para guardar o consumo de almocos nos 7 dias da semana
    int almocos[7];
    int soma = 0;
    float media = 0.0;
    int i;

    // Nomes dos dias para organizar a exibicao
    char dias[7][15] = {
        "Segunda-feira",
        "Terca-feira",
        "Quarta-feira",
        "Quinta-feira",
        "Sexta-feira",
        "Sabado",
        "Domingo"
    };

    
    printf("Sistema de Controle de Almoço\n");
    printf("Analise de Consumo Semanal de Almoços\n\n");

    // leitura dos dados de cada dia
    for (i = 0; i < 7; i++) {
        printf("Digite a quantidade de almocos servidos na %s: ", dias[i]);
        scanf("%d", &almocos[i]);
        soma = soma + almocos[i]; // Acumula o total
    }

    // Calculo da media semanal
    media = (float)soma / 7;

    // relatorio final
    
    printf("RELATORIO SEMANAL\n");
   
    
    for (i = 0; i < 7; i++) {
        printf("%s: %d almocos\n", dias[i], almocos[i]);
    }

    printf("-------------------------------------------\n");
    printf("Total de almocos servidos na semana: %d\n", soma);
    printf("Media diaria de almocos: %.2f\n", media);

    return 0;
}