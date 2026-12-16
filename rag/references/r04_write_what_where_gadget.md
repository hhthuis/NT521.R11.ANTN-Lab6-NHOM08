# Ghi chuoi tuy y vao bo nho bang gadget "write-what-where"
Neu chuoi can dung (vi du "/bin/sh") KHONG co san trong binary (khong tim
thay bang `ROPgadget --binary <file> --string '/bin/sh'`), co the TU GHI
chuoi do vao mot vung nho ghi duoc (thuong la .bss hoac .data, vi day la
cac section co quyen ghi - kiem tra bang `readelf -S <file> | grep -E
'\.bss|\.data'`), bang cach tim 1 gadget dang:
`mov dword ptr [reg1], reg2 ; ret`
Gadget nay ghi gia tri dang luu trong reg2 vao dia chi ma reg1 dang tro toi.
Ket hop voi gadget pop/popal de lan luot: (1) set reg1 = dia chi dich trong
.bss, reg2 = 4 byte dau cua chuoi can ghi, roi goi gadget ghi; (2) lap lai
cho 4 byte tiep theo cua chuoi (dia chi dich + 4), cho den khi ghi du ca
chuoi VA BYTE NULL ket thuc.
CHU Y QUAN TRONG (loi thuong gap): khi chia chuoi thanh cac doan 4-byte de
ghi, phai chia CHINH XAC tung ky tu lien tiep cua chuoi goc - vi du chuoi
"/bin/sh" (7 ky tu + 1 byte NULL = 8 byte) phai chia thanh "/bin" (4 byte
dau) va "/sh\0" (4 byte sau, VAN CO dau "/" vi day la ky tu thu 5 cua chuoi
goc) - KHONG duoc bo sot ky tu nao khi chia, neu khong chuoi ghi duoc ra se
sai (vi du thieu dau "/" giua "bin" va "sh" se thanh 1 duong dan khong ton
tai, khien execve() tra ve loi ENOENT thay vi mo shell).
