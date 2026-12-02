#include <stdio.h>

int main() {
    int choice;
    do {
        printf("\n---- SMART UTILITY HUB ----\n");
        printf("1. Calculator\n");
        printf("2. Temperature Converter\n");
        printf("3. Exit\n");
        printf("Enter the choice number (1, 2, 3): ");
        scanf("%d", &choice);

        switch(choice) {
            case 1: { 
                char op;
    
                printf("Enter the operator sign (+, -, *, /): ");
                scanf(" %c", &op);

                float a, b;
                printf("Enter the two numbers: ");
                scanf("%f %f", &a, &b); 

                switch(op) {
                    case '+':
                        printf("Result: %.2f\n", a + b);
                        break;
                    case '-':
                        printf("Result: %.2f\n", a - b);
                        break;
                    case '*':
                        printf("Result: %.2f\n", a * b);
                        break;
                    case '/':
                        if (b != 0) {
                            printf("Result: %.2f\n", a / b);
                        } else {
                            printf("Error! Any number cannot be divided by 0!!\n");
                        }
                        break;
                    default:
                        printf("Error !! You chose the wrong operator.\n");
                }
                break;
            }
            case 2: {
                int AB;
                printf("Select the converter - 4 (Celsius to Fahrenheit), 5 (Fahrenheit to Celsius): ");
                scanf("%d", &AB);

                if (AB == 4) {
                    float c, f;
                    printf("Enter Celsius: ");
                    scanf("%f", &c);
                    f = (c * 9.0 / 5.0) + 32;
                    printf("Fahrenheit is %.2f\n", f);
                } else if (AB == 5) {
                    float cel, fa;
                    printf("Enter Fahrenheit: ");
                    scanf("%f", &fa); 
                    cel = (fa - 32) * 5.0 / 9.0; 
                    printf("Celsius is %.2f\n", cel);
                } else {
                    printf("You chose the wrong option\n");
                }
                break;
            }
            case 3:
                printf("Exiting.....\n");
                break;
            default:
                printf("You chose the wrong option\n");
        }
    } while (choice != 3);

    return 0;
