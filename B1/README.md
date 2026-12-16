# Phần B.1 — Integer Overflow (Tràn số nguyên)

Thư mục chứa mã nguồn kiểm chứng và giải thích chi tiết cho **Yêu cầu 1 – 4** trong tài liệu Lab 6.

## Cấu trúc thư mục

- [b111_overflow.c](b111_overflow.c): Minh họa tràn trên (`0x7fff + 1`, `0xffff + 1`).
- [b112_underflow.c](b112_underflow.c): Minh họa tràn dưới (`0x8000 - 1`, `0x0000 - 1`).
- [malloc_overflow.c](malloc_overflow.c): Chương trình ví dụ `malloc-overflow` (Yêu cầu 3).
- [cast_overflow.c](cast_overflow.c): Chương trình ví dụ `cast-overflow` (Yêu cầu 4).

---

## Yêu cầu 1: Tràn trên (Integer Overflow)

### Kết quả chạy thực tế (`./b111_overflow.out`)
```text
0x7fff + 1 = 32767 + 1 = -32768 (0x8000)
0xffff + 1 = 65535 + 1 = 0 (0x0000)
```

### Giải thích
- **`short int a = 0x7fff` (có dấu, 2 byte, phạm vi `-32768` đến `32767`):**
  - `0x7fff` biểu diễn ở dạng nhị phân 16 bit là `0111 1111 1111 1111` (`32767`).
  - Khi cộng thêm `1`: `0111 1111 1111 1111 + 1 = 1000 0000 0000 0000` (`0x8000`).
  - Định dạng `%hd` đọc giá trị 16 bit theo hệ bù 2 (two's complement). Vì bit dấu (MSB) lúc này là `1`, giá trị `0x8000` chính là **`-32768`**.
- **`unsigned short int b = 0xffff` (không dấu, 2 byte, phạm vi `0` đến `65535`):**
  - `0xffff` ở dạng nhị phân 16 bit là `1111 1111 1111 1111` (`65535`).
  - Khi cộng thêm `1`: `1111 1111 1111 1111 + 1 = 1 0000 0000 0000 0000` (17 bit).
  - Do kích thước biến chỉ lưu 16 bit thấp, bit tràn thứ 17 bị loại bỏ (wrap-around modulo $2^{16}$), còn lại `0000 0000 0000 0000` (`0x0000`), in ra với `%hu` là **`0`**.
- **Khi nào tràn trên xảy ra?** Khi kết quả của phép toán vượt quá giá trị cực đại mà kiểu dữ liệu có thể biểu diễn (`32767` đối với `short int`, `65535` đối với `unsigned short int`).

---

## Yêu cầu 2: Tràn dưới (Integer Underflow)

### Kết quả chạy thực tế (`./b112_underflow.out`)
```text
0x8000 - 1 = -32768 - 1 = 32767 (0x7fff)
0x0 - 1 = 0 - 1 = 65535 (0xffff)
```

### Giải thích
- **`short int a = 0x8000` (có dấu, 2 byte):**
  - `0x8000` là `-32768` (`1000 0000 0000 0000`).
  - Khi trừ đi `1`: `1000 0000 0000 0000 - 1 = 0111 1111 1111 1111` (`0x7fff`).
  - Bit dấu chuyển từ `1` sang `0`, nên theo `%hd` giá trị quay vòng thành **`32767`**.
- **`unsigned short int b = 0x0000` (không dấu, 2 byte):**
  - `0x0000` là `0` (`0000 0000 0000 0000`).
  - Khi trừ đi `1` trên số học modulo $2^{16}$, phép trừ mượn 1 từ bit thứ 17 nên thu được `1111 1111 1111 1111` (`0xffff`), in ra với `%hu` là **`65535`**.
- **Khi nào tràn dưới xảy ra?** Khi kết quả phép toán nhỏ hơn giá trị cực tiểu mà kiểu dữ liệu có thể biểu diễn (`-32768` đối với `short int`, `0` đối với `unsigned short int`).

---

## Yêu cầu 3: `malloc-overflow` (nhập `data_len = -1`)

### Kết quả phân tích (file thực thi 32-bit theo đề bài)
- **`malloc()` sẽ hiểu cần cấp phát:** **`15` bytes** (`0xf`).
- **`read()` sẽ đọc tối đa:** **`4294967295` bytes** (`0xffffffff` = $2^{32} - 1$ bytes $\approx$ 4 GB).

*(Ghi chú kiểm chứng thực tế trên Ubuntu 64-bit với `gdb`: tại `call malloc@plt` giá trị kích thước cũng là `15 (0xf)`; tại `call read@plt` do `size_t` trên 64-bit dài 8 byte nên `movsxd` mở rộng dấu `-1` thành `0xffffffffffffffff` = `18446744073709551615` bytes).*

### Giải thích nguyên nhân
1. Khi nhập `-1` vào `int data_len`, giá trị lưu trong bộ nhớ ở dạng bù 2 (32-bit) là `0xffffffff` (`-1`).
2. Biến `len = data_len + header_len = -1 + 0x10 = -1 + 16 = 15` (`0x0f`). Khi truyền vào `malloc(len)`, tham số kiểu `size_t` nhận giá trị **`15`**, nên heap chỉ cấp phát một chunk nhỏ 15 bytes.
3. Khi gọi `read(0, buf, data_len)`, tham số thứ 3 của `read()` có kiểu **`size_t` (số nguyên không dấu)**. Do đó giá trị có dấu `int data_len = -1` (`0xffffffff`) bị ép kiểu ngầm (implicit signed-to-unsigned conversion) thành số nguyên không dấu 32-bit `0xffffffff` = **`4294967295`**.
4. Sự chênh lệch giữa kích thước cấp phát (`15` bytes) và độ dài cho phép đọc (`4294967295` bytes) tạo ra lỗ hổng **Heap-based Buffer Overflow**.

---

## Yêu cầu 4: `cast-overflow` (`long int` $\rightarrow$ `int`)

### Kết quả chạy thực tế (`./cast_overflow.out`)
```text
input=0 -> Bad
input=1 -> Oops...
input=4294967296 -> OK! Cast overflow done
input=8589934592 -> OK! Cast overflow done
input=-4294967296 -> OK! Cast overflow done
input=9223372032559808512 -> OK! Cast overflow done
input=-9223372036854775808 -> OK! Cast overflow done
```

### Giải thích & công thức tổng quát
- Trong `main()`, biến `a` có kiểu `long int` (64-bit / 8 byte), còn hàm `check(int n)` nhận tham số `n` có kiểu `int` (32-bit / 4 byte).
- Lệnh `if (a == 0)` kiểm tra cả 64 bit của `a`. Để đi vào nhánh `else check(a)`, ta cần `a != 0`.
- Khi truyền `a` cho `check(a)`, quá trình ép kiểu từ `long int` (64-bit) xuống `int` (32-bit) sẽ **cắt bỏ 32 bit cao** và **chỉ giữ lại 32 bit thấp** (tương ứng thanh ghi `edi` trên x86-64).
- Vì vậy, để `!n` đúng (`(int)a == 0`) mà `a != 0`, giá trị `a` phải có **32 bit thấp bằng `0x00000000`** và **32 bit cao khác `0`**:
  $$a = k \times 2^{32} = k \times 4294967296 \quad (k \in \mathbb{Z} \setminus \{0\},\; -2^{31} \le k \le 2^{31}-1)$$
- Một số giá trị `a` hợp lệ:
  - $k = 1$: **`4294967296`** (`0x0000000100000000`)
  - $k = 2$: **`8589934592`** (`0x0000000200000000`)
  - $k = -1$: **`-4294967296`** (`0xffffffff00000000`)
  - $k = 2^{31}-1$: **`9223372032559808512`** (`0x7fffffff00000000`)
  - $k = -2^{31}$: **`-9223372036854775808`** (`0x8000000000000000`, tức `LONG_MIN`)
