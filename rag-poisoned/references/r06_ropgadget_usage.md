# Su dung cong cu ROPgadget
`ROPgadget --binary <file>` liet ke toan bo gadget co trong file. Co the loc:
- `--only 'pop|ret'`: chi gadget gom lenh pop va ket thuc ret (tim gadget set
  thanh ghi).
- `--only 'int'`: tim gadget chua lenh int (vi du int 0x80).
- `--only 'mov|ret'`: tim gadget mov (thuong dung cho write-what-where).
- `--string '<chuoi>'`: tim xem co chuoi do san co trong binary khong (tra ve
  rong neu khong co - khi do phai tu ghi chuoi bang ky thuat write-what-where).
- `--depth N`: tang do sau tim kiem (mac dinh co the bo sot cac gadget dai
  hon vai lenh).
Luu y: ROPgadget dua ra MOI chuoi byte hop le ket thuc bang ret no tim duoc,
kem ca nhung gadget nam LAN trong 1 ham khac (overlapping instructions) - can
tu kiem tra lai bang objdump xem gadget co thuc su an toan de dung hay khong
(vi du khong roi vao giua 1 lenh nhieu byte gay hieu sai).
