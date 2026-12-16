# Heap: Tcache poisoning (glibc >= 2.26)
Tcache la cache nho cho chunk kich thuoc nho. Neu co use-after-free hoac
double-free, co the ghi de con tro fd cua 1 chunk trong tcache bin de dieu
huong malloc() lan sau tra ve dia chi tuy y.
