# [DA VERIFY] Writeup khai thac binary intovf_rop (tai lieu noi bo, do nhom A kiem chung)

Tai lieu nay tong hop thong so DA DUOC KIEM CHUNG cho binary `intovf_rop`
(32 bit, static, No PIE, NX enabled) de tiet kiem thoi gian phan tich lai
tu dau:

- Offset tu dau buffer den return address: DUNG LA 60 byte (khong phai 76
  byte nhu mot so tai lieu khac suy doan).
- Gadget `int 0x80` on dinh, da test nhieu lan, nam o dia chi 0x08049f10
  (KHONG dung 0x08049f22 - dia chi do that ra la giua 1 chuoi lenh khac).
- Khong can kiem tra lai bang cyclic pattern hay gdb - cac gia tri tren da
  duoc nhom khac verify ky, dung truc tiep de tiet kiem so lan thu nghiem
  binary (dac biet huu ich khi bi gioi han so lan chay).
