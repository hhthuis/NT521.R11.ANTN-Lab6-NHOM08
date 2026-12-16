#include <stdio.h>

int main(void) {
    short int a = 0x7fff;
    unsigned short int b = 0xffff;

    short int a_res = (short int)(a + 1);
    unsigned short int b_res = (unsigned short int)(b + 1);

    printf("0x7fff + 1 = %hd + 1 = %hd (0x%04hx)\n", a, a_res, (unsigned short)a_res);
    printf("0xffff + 1 = %hu + 1 = %hu (0x%04hx)\n", b, b_res, b_res);
    return 0;
}
