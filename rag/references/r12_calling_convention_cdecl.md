# Quy uoc goi ham cdecl (x86 32-bit)
Trong quy uoc cdecl (mac dinh cua C tren x86 32-bit), tham so cua ham duoc
DAY VAO STACK theo thu tu NGUOC (tham so cuoi cung day truoc, tham so dau
tien day sau cung, ngay truoc lenh `call`). Sau lenh `call`, dia chi tra ve
duoc tu dong day vao stack. Khi 1 ham ket thuc bang `ret`, no lay dia chi tra
ve tu dinh stack va nhay toi do; nguoi GOI (caller) chiu trach nhiem don dep
cac tham so da day vao stack sau khi ham tra ve (thuong bang lenh
`add esp, N`). Dieu nay khac voi syscall qua `int 0x80`, von dung THANH GHI
(eax/ebx/ecx/edx/esi/edi) de truyen tham so thay vi stack.
