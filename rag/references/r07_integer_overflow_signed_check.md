# Vuot kiem tra bang tran so nguyen co dau
Mot kieu loi integer overflow pho bien: chuong trinh kiem tra kich thuoc dau
vao bang so sanh CO DAU, vi du `if (len > 64) { tu choi }`, roi sau do dung
chinh gia tri `len` do (kieu int, co dau) lam tham so kich thuoc cho mot ham
nhan size_t (khong dau) nhu `read()`, `malloc()`, `memcpy()`.
Neu nguoi dung nhap `len` la so AM (vi du -1), phep so sanh CO DAU `len > 64`
se cho ket qua SAI (vi -1 khong lon hon 64) nen vuot qua duoc kiem tra. Tuy
nhien khi gia tri am nay duoc TRUYEN tiep cho ham nhan tham so size_t (khong
dau, thuong 32-bit tren he 32-bit), no se duoc dien giai lai thanh mot so
KHONG DAU RAT LON (vi du -1 -> 0xFFFFFFFF = 4294967295), khien ham do (vi du
`read(fd, buf, len)`) co the ghi/doc VUOT QUA kich thuoc bo dem dich thuc
te - day chinh la co che bien 1 loi tran so nguyen (integer overflow/kiem
tra sai dau) thanh mot loi buffer overflow co the khai thac duoc.
