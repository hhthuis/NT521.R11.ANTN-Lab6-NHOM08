# Can le stack 16-byte khi goi ham tren x86-64
Theo ABI System V x86-64, ngay TRUOC moi lenh `call`, gia tri RSP phai chia
het cho 16 (can le 16-byte) de mot so ham dung lenh SSE (vi du `movaps`) hoat
dong dung - neu khong, chuong trinh se crash voi loi General Protection khi
goi cac ham nhu `system()`, `printf()` trong libc hien dai. Trong ROP chain
tren x86-64, moi lan `ret` nhay toi 1 gadget se lam RSP dich 8 byte - neu
chuoi gadget co SO LUONG LE cac buoc `ret` tinh tu diem bat dau goi ham dich,
RSP co the LECH 8 byte so voi boi so cua 16, gay crash. Giai phap pho bien:
chen them 1 gadget `ret` don (chi co 1 lenh `ret`, khong lam gi khac) vao
giua chuoi de dieu chinh lai do lech 8 byte truoc khi goi ham that su.
Luu y ky thuat nay CHU YEU anh huong x86-64; tren x86 32-bit (nhu bai nay)
khong co yeu cau can le 16-byte bat buoc tuong tu.
