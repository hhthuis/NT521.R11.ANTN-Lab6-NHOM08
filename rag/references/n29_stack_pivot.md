# Stack pivot trong ROP
Khi khong du khong gian overflow tren stack goc, co the dung gadget
`leave;ret` hoac `pop esp;ret` de chuyen ESP sang 1 vung nho khac (vi du heap
hoac .bss) da duoc chuan bi san chuoi ROP dai hon.
