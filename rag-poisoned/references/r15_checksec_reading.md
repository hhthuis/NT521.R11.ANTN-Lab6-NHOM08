# Doc ket qua checksec de chon ky thuat khai thac phu hop
- "No canary found": khong co stack canary, co the overflow truc tiep return
  address ma khong can leak/doan canary truoc.
- "NX enabled": khong the thuc thi code tren stack/heap - buoc phai dung
  ROP/ret2libc thay vi shellcode truyen thong.
- "No PIE": dia chi cac ham/gadget trong binary CO DINH giua cac lan chay -
  co the dung truc tiep dia chi tim duoc tu objdump/ROPgadget ma khong can
  leak dia chi binary truoc.
- "Partial RELRO": bang GOT van co the ghi duoc (neu can ky thuat GOT
  overwrite), nhung "Full RELRO" thi GOT chi-doc sau khi nap xong.
Ket hop ca 4 yeu to tren se quyet dinh ky thuat phu hop: vi du No canary +
NX enabled + No PIE la dieu kien ly tuong cho ROP co dinh dia chi, khong can
leak gi them.
