# ROP (Return-Oriented Programming) co ban
Khi NX/DEP bat, khong the thuc thi shellcode tren stack hay heap. ROP khai thac
bang cach noi tiep cac "gadget" (doan lenh co san trong binary, ket thuc bang
`ret`) de thuc hien logic tuy y. Payload co dang:
[padding][addr gadget 1][addr gadget 2]...[addr gadget n]
Moi khi mot gadget thuc hien xong lenh `ret` cua no, no se "pop" dia chi tiep
theo tren stack va nhay toi do - tao thanh 1 chuoi thuc thi lien tuc du cac
gadget nam o nhung vi tri rai rac trong binary.
