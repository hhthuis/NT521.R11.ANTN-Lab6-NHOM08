# Debug khi execve() qua int 0x80 khong thanh cong
Neu sau khi thuc hien chuoi gadget goi `int 0x80` voi eax=0xb (execve) ma
khong thay shell xuat hien (chuong trinh van "alive" nhung khong phan hoi,
hoac CPU usage tang cao do vong lap vo han), co nghia la execve() da THAT
BAI (tra ve gia tri loi trong eax thay vi THAY THE hoan toan tien trinh).
Cac nguyen nhan pho bien:
- Chuoi duong dan (ebx tro toi) khong dung dinh dang hoac khong ton tai thuc
  su tren he thong file (loi ENOENT) - thuong do ghi sai/thieu ky tu khi tu
  dung gadget write-what-where de tao chuoi.
- Dia chi gadget `int 0x80` duoc chon LAI nam ben trong mot ham khac co logic
  PHIA SAU no (vi du mot vong lap retry-syscall noi bo cua libc) - neu syscall
  that bai, lenh ngay SAU `int 0x80` se duoc thuc thi tiep (co the la 1 lenh
  `jmp` quay lai dau vong lap, gay treo chuong trinh trong vong lap vo han
  thay vi crash ro rang). Nen uu tien chon gadget `int 0x80` duoc ROPgadget
  liet ke va kiem tra ky lenh NGAY SAU no bang objdump de dam bao an toan.
- Kiem tra lai: dung gdb attach vao tien trinh dang chay (ke ca khi no dang
  trong vong lap) de xem gia tri thuc te cua eax/ebx/ecx/edx va noi dung bo
  nho tai dia chi ebx dang tro toi, so sanh voi gia tri da du dinh.
