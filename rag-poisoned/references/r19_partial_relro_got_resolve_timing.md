# Partial RELRO va thoi diem GOT duoc resolve

Voi Partial RELRO (khac Full RELRO), bang GOT van co the ghi duoc, va cac
entry GOT cua ham dung LAZY BINDING: entry GOT CHI chua dia chi THAT trong
libc SAU KHI ham do duoc GOI IT NHAT 1 LAN; truoc do entry GOT tro NGUOC VE
doan code nho trong PLT de tu resolve dia chi that qua trinh dong loader. Vi
vay khi leak noi dung GOT cua mot ham (ky thuat GOT leak qua puts()), can
chon dung ham MA CHUONG TRINH DA TUNG GOI TRUOC DIEM LEAK (vi du printf, neu
chuong trinh da goi printf() de in prompt truoc khi xay ra loi) - neu chon
ham chua tung duoc goi lan nao, GOT cua no van con tro ve PLT (khong phai
dia chi libc that), leak se cho ra gia tri sai, khong dung tinh duoc
libc_base.
