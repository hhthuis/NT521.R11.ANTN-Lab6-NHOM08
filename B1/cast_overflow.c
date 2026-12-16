#include <stdio.h>

void check(int n) {
    if (!n)
        printf("OK! Cast overflow done\n");
    else
        printf("Oops...\n");
}

int main(void) {
    long int a;
    scanf("%ld", &a);
    if (a == 0)
        printf("Bad\n");
    else
        check(a);
    return 0;
}
