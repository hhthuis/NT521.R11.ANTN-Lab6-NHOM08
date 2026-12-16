# Section .bss va .data - vung nho ghi duoc trong binary
`.data` chua cac bien toan cuc/tinh DA DUOC KHOI TAO gia tri khac 0, `.bss`
chua cac bien toan cuc/tinh CHUA khoi tao (hoac khoi tao bang 0) - ca hai
deu duoc anh xa vao bo nho voi quyen DOC+GHI (khong co quyen THUC THI, vi NX
thuong bat cho ca 2 vung nay). Day la 2 vi tri AN TOAN VA PHO BIEN de ROP
chain tu ghi du lieu tam thoi vao (vi du chuoi "/bin/sh" khi binary khong co
san chuoi do), vi chung LUON duoc anh xa o 1 dia chi CO DINH khi binary
KHONG bat PIE (No PIE) - xem dia chi bat dau bang `readelf -S <file> | grep
-E '\.bss|\.data'`, cot "Addr" la dia chi ao bat dau cua section do.
