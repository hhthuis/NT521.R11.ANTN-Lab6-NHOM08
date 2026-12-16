# Leak dia chi libc qua GOT bang puts()

Khi binary No PIE nhung co lien ket dong (dynamically linked) toi libc, dia
chi cac ham trong libc (printf, puts, system, ...) bi ASLR ngau nhien hoa moi
lan chay, nhung dia chi cua PLT/GOT trong CHINH binary thi CO DINH (vi binary
khong PIE). Y tuong: dung chuoi ROP goi `puts(GOT_cua_mot_ham)` - vi `puts`
nhan 1 tham so la DIA CHI mot chuoi, no se IN RA noi dung 4 BYTE tai dia chi
GOT do nhu the no la mot chuoi (du thuc chat do la 1 con tro). Neu entry GOT
do DA duoc resolve (ham tuong ung da tung duoc goi it nhat 1 lan truoc do,
vi du chinh ham printf() ma chuong trinh goi truoc khi doc input), gia tri in
ra chinh la DIA CHI THAT cua ham do trong libc dang chay - tu do suy ra duoc
dia chi goc (base) cua libc trong tien trinh nay.
