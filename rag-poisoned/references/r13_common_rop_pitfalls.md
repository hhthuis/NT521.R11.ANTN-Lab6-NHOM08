# Cac loi thuong gap khi dung ROP
1. Offset sai do khong do thuc nghiem (dung so lieu tu binary/moi truong
   khac) - luon do lai bang cyclic/gdb tren chinh binary dang khai thac.
2. Chia chuoi can ghi (khi dung write-what-where) khong dung tung ky tu lien
   tiep - de sot hoac them thua 1 ky tu giua cac doan 4-byte, dan den chuoi
   ghi ra sai (vi du thieu dau phan cach "/" giua cac thanh phan duong dan).
3. Chon nham gadget `int 0x80`/goi ham nam LAN trong 1 doan code co logic
   PHIA SAU phuc tap (vi du vong lap) - khi syscall/ham goi that bai, chuong
   trinh roi vao trang thai khong mong muon (treo, crash sai vi tri) thay vi
   bao loi ro rang.
4. Quen rang gia tri ESP bi POPAL "bo qua" (khong nap) van CHIEM 1 o nho
   4-byte tren stack - thieu o nay se lam LECH toan bo cac gia tri pop vao
   thanh ghi phia sau trong cung 1 lenh popal.
5. Khong kiem tra lai bang cach GAY CRASH CO CHU DICH (vi du dat 1 dia chi
   khong hop le lam buoc cuoi cua tung giai doan) de xac nhan tung buoc trong
   chuoi gadget thuc su duoc thuc thi dung thu tu, truoc khi ghep toan bo
   chuoi day du lai - giup khoanh vung chinh xac buoc nao sai neu co loi.
