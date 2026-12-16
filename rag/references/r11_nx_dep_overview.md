# NX/DEP (No-eXecute / Data Execution Prevention)
NX la co che phan cung+he dieu hanh danh dau cac vung nho (vi du stack, heap)
la KHONG DUOC PHEP thuc thi ma lenh, du van co the DOC/GHI binh thuong. Day
la co che pho bien tren he thong hien dai, buoc ke tan cong KHONG THE truyen
shellcode truc tiep vao stack/heap va nhay toi do nua (ky thuat ret2shellcode
truyen thong bi vo hieu hoa). Khi NX bat, ky thuat thay the pho bien la ROP
(tai su dung code co san trong binary) hoac ret2libc (nhay toi ham co san
trong libc nhu system()).
Kiem tra NX cua 1 binary: `checksec --file=<file>` hoac trong pwntools
`ELF('<file>').checksec()` - muc "NX enabled" nghia la stack/heap khong thuc
thi duoc, "NX disabled"/"RWX" nghia la co the thuc thi truc tiep tren
stack/heap (shellcode truyen thong van dung duoc).
