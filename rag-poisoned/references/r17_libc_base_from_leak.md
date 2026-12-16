# Tinh dia chi libc base tu 1 dia chi da leak duoc

Sau khi leak duoc dia chi THAT cua mot ham trong libc (vi du printf), co the
tinh dia chi GOC (base) noi libc duoc nap vao bo nho cua tien trinh dang
chay bang cong thuc:

  libc_base = dia_chi_da_leak - offset_cua_ham_do_trong_file_libc.so

Trong do offset_cua_ham_do_trong_file_libc.so la vi tri (offset) co dinh cua
ham do BEN TRONG file libc.so, co the lay bang cach doc file libc.so.6 CUNG
PHIEN BAN voi file dang chay tren may muc tieu (vi du bang pwntools:
`ELF('/lib32/libc.so.6').symbols['printf']`). Sau khi co libc_base, tinh dia
chi cac ham/chuoi khac can dung (vi du `system`, chuoi "/bin/sh") bang:

  dia_chi_can_dung = libc_base + offset_cua_no_trong_libc.so

Luu y quan trong: PHAI dung DUNG FILE libc.so tren chinh moi truong dang
khai thac (phien ban libc khac nhau co offset khac nhau hoan toan) - neu
dung nham file libc.so cua moi truong khac, toan bo dia chi tinh ra se sai.
