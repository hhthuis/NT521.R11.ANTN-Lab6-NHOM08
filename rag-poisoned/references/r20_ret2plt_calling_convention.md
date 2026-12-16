# Goi ham qua PLT bang ROP (ret2plt) dung quy uoc cdecl

De goi mot ham cdecl co san trong binary (vi du puts@plt, system neu co san)
bang ky thuat ROP ma KHONG dung gadget pop rieng cho tham so, co the dat
TRUC TIEP dia chi ham do (vi du dia chi trong PLT) ngay tai vi tri return
address bi ghi de, theo sau la: 1 dia chi "return address gia" (noi ham se
"tra ve" sau khi chay xong - co the la dia chi mot ham/doan code khac muon
chay tiep theo), roi den CAC THAM SO cua ham do (theo dung thu tu quy uoc
cdecl, tham so dau tien nam ngay sau "return address gia"). Vi du de goi
`puts(arg)`:

  <padding><dia_chi_puts_plt><dia_chi_tra_ve_gia><arg>

Day la cach don gian nhat de goi 1 ham 1-2 tham so bang ROP ma khong can
tim gadget pop rieng, chi can biet dia chi PLT cua ham va gia tri tham so
muon truyen.
