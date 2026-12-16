# Xac dinh offset tu buffer toi return address (cho ROP)
Cach xac dinh chinh xac (khong doan): dung `cyclic()` cua pwntools de tao 1
chuoi pattern duy nhat, gui vao chuong trinh thay cho du lieu binh thuong,
de chuong trinh crash, roi dung gdb xem gia tri EIP (hoac gia tri tai dinh
stack ngay truoc lenh `ret` neu da dat breakpoint o do) va dung ham
`cyclic_find()` de suy ra offset chinh xac.
LUU Y QUAN TRONG khi chuong trinh doc input bang NHIEU LOI GOI KHAC NHAU
(vi du 1 lan `scanf` lay do dai roi 1 lan `read()` rieng lay du lieu): neu
dua toan bo input (ca phan cho scanf lan phan cho read) vao CHUNG 1 file roi
redirect qua `<` khi chay duoi gdb, lop dem (buffering) cua ham `scanf` co
the DOC TRUOC (read-ahead) mot luong lon du lieu tu file ngay trong luc goi
scanf, khien lenh `read()` phia sau KHONG CON DU LIEU de doc nua (vi scanf
da "an" mat du lieu vao bo dem noi bo cua no). Trieu chung: payload khong
gay duoc overflow du dung offset, chuong trinh ket thuc binh thuong. Cach
tranh: gui du lieu THEO TUNG GIAI DOAN rieng biet qua tien trinh dang song
(pwntools `process()` + `sendline()`/`send()` tung lan, co `recvuntil()` cho
dung prompt giua cac lan gui) thay vi dung file redirect gop chung mot lan.
