#include <stdio.h>

int main(void) {
    short int a = (short int)0x8000;
    unsigned short int b = 0x0000;

    short int a_res = (short int)(a - 1);
    unsigned short int b_res = (unsigned short int)(b - 1);

    printf("0x8000 - 1 = %hd - 1 = %hd (0x%04hx)\n", a, a_res, (unsigned short)a_res);
    printf("0x0 - 1 = %hu - 1 = %hu (0x%04hx)\n", b, b_res, b_res);
    return 0;
}
