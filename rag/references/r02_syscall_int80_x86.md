# Goi syscall truc tiep qua int 0x80 (x86 32-bit)
Tren Linux x86 32-bit, co the goi syscall TRUC TIEP (khong qua glibc wrapper)
bang lenh `int 0x80`. Quy uoc thanh ghi:
- eax = so hieu syscall (syscall number)
- ebx = tham so thu 1
- ecx = tham so thu 2
- edx = tham so thu 3
- esi = tham so thu 4, edi = tham so thu 5
Voi `execve(const char *path, char *const argv[], char *const envp[])`,
syscall number la 11 (0xb). De lay shell: eax=0xb, ebx=dia chi chuoi
"/bin/sh\0", ecx=0 (argv = NULL duoc kernel chap nhan), edx=0 (envp = NULL).
Sau khi set du cac thanh ghi, nhay toi dia chi chua lenh `int 0x80` (tim bang
`ROPgadget --binary <file> --only 'int'`).
