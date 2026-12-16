# Format string bug - leak du lieu
printf(buf) voi buf la input nguoi dung co the bi khai thac bang %x/%p/%s de
doc du lieu tren stack hoac tai dia chi tuy y (ket hop GOT).
