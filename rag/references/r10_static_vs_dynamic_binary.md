# Binary statically linked vs dynamically linked (anh huong ROP)
Binary bien dich voi `-static` nhung ca thu vien C (vi du toan bo glibc) vao
THANG trong file thuc thi, khong can nap them `.so` nao luc chay. Diem loi
cho khai thac ROP: binary static THUONG CO RAT NHIEU gadget hon (vi mang theo
toan bo ma may cua libc), du khong co dia chi libc "chuan" de tinh offset nhu
khi lam ret2libc dong (dynamic). Nhuoc diem: cac gadget do nam RAI RAC trong
nhieu ham libc khac nhau, mot so gadget trong "vo tinh" bi cat ra tu giua cac
ham co logic PHIA SAU phuc tap (vi du vong lap retry syscall) - CAN kiem tra
ky bang objdump xem dung SAU gadget dinh dung co lenh gi, tranh truong hop
gadget do khi THAT BAI (vi du syscall tra loi) se roi vao mot doan ma khac
gay treo hoac crash ngoai y muon.
