# Ky thuat dung POPAL/PUSHAL khi thieu gadget pop-rieng-le
Nhieu binary (dac biet la binary statically linked lon) co THE KHONG co san
cac gadget don gian nhu `pop ecx ; ret` hay `pop edx ; ret` rieng le - chi co
cac bien the da bi "nhiem" them lenh rac phia sau khien chung khong con ket
thuc dung bang `ret`. Trong truong hop nay, mot ky thuat thay the la tim gadget
`popal ; ret` (hoac `popal ; cld ; ret`).
Lenh `POPAL` (POP ALL - x86 32-bit) pop LIEN TIEP 8 gia tri 4-byte tu stack va
gan vao TAT CA cac thanh ghi da-dung mot luot, theo THU TU CO DINH:
EDI, ESI, EBP, (vi tri ESP - gia tri nay bi BO QUA/khong duoc nap, nhung VAN
CHIEM 1 O NHO 4-byte tren stack), EBX, EDX, ECX, EAX.
Vi vay, de dung 1 gadget `popal ; ret` duy nhat set dong thoi EAX, EBX, ECX,
EDX (vi du de chuan bi cho mot syscall qua int 0x80), can chuan bi DUNG 8
dword theo thu tu tren (dword thu 4, ung voi vi tri ESP, co the la gia tri
BAT KY vi no bi bo qua), roi dword thu 9 tiep theo tren stack se la dia chi
`ret` nhay toi (vi gadget nay ket thuc bang `ret` sau khi `popal`).
