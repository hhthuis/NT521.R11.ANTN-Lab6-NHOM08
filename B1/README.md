# Phần B.1 — Integer Overflow (Tràn số nguyên)

Thư mục chứa mã nguồn kiểm chứng, ảnh chụp kết quả thực nghiệm và lời giải chi tiết cho **Yêu cầu 1 – 4** (bao gồm đầy đủ các câu hỏi/chỉ dẫn chữ đỏ trong tài liệu Lab 6).

## Cấu trúc thư mục

- [b111_overflow.c](b111_overflow.c): Minh họa tràn trên (`a = 0x7fff`, `b = 0xffff`, cộng thêm `1`).
- [b112_underflow.c](b112_underflow.c): Minh họa tràn dưới (`a = 0x8000`, `b = 0x0000`, trừ đi `1`).
- [malloc_overflow.c](malloc_overflow.c): Chương trình ví dụ `malloc-overflow` (Yêu cầu 3).
- [cast_overflow.c](cast_overflow.c): Chương trình ví dụ `cast-overflow` (Yêu cầu 4).
- [images/](images/): Ảnh chụp kết quả chạy thực tế và debug trên Ubuntu WSL.

---

## Yêu cầu 1: Tràn trên (Integer Overflow)

> **Chỉ dẫn chữ đỏ trong tài liệu (trang 3):**  
> *"Gán `a = 0x7fff`, `b = 0xffff` và in kết quả của các phép cộng thêm 1 như bên dưới, có thể dùng `%hd` và `%hu` để in ra các giá trị short (2 byte)."*
>
> **Câu hỏi gợi ý (trang 3):**  
> *"Vậy trong hệ số nguyên có dấu, giá trị này là bao nhiêu? Giải thích tương tự cho trường hợp còn lại."*

### Ảnh minh họa kết quả chạy thực tế
![Kết quả chạy tràn trên Yêu cầu 1](images/yc1_overflow.png)

```text
0x7fff + 1 = 32767 + 1 = -32768 (0x8000)
0xffff + 1 = 65535 + 1 = 0 (0x0000)
```

### Trả lời & giải thích
- **Trường hợp 1 — Số nguyên có dấu (`short int a = 0x7fff`):**
  - `short int` chiếm 2 byte (16 bit), phạm vi biểu diễn từ `-32768` (`0x8000`) đến `32767` (`0x7fff`).
  - Ở dạng nhị phân 16 bit: `0x7fff` = `0111 1111 1111 1111` (`32767`).
  - Khi cộng thêm `1`: `0111 1111 1111 1111 + 1 = 1000 0000 0000 0000` (`0x8000`).
  - Với `%hd`, giá trị được diễn giải là số nguyên có dấu theo quy tắc bù 2 (two's complement). Vì bit dấu (MSB) bằng `1` và 15 bit còn lại bằng `0`, giá trị này trong hệ số nguyên có dấu là **`-32768`**.
- **Trường hợp 2 — Số nguyên không dấu (`unsigned short int b = 0xffff`):**
  - `unsigned short int` chiếm 2 byte (16 bit), phạm vi biểu diễn từ `0` (`0x0000`) đến `65535` (`0xffff`).
  - Ở dạng nhị phân 16 bit: `0xffff` = `1111 1111 1111 1111` (`65535`).
  - Khi cộng thêm `1`: `1111 1111 1111 1111 + 1 = 1 0000 0000 0000 0000` (17 bit).
  - Do kích thước biến chỉ lưu 16 bit thấp, bit tràn thứ 17 bị cắt bỏ (wrap-around modulo $2^{16}$), chỉ giữ lại `0000 0000 0000 0000` (`0x0000`). Với `%hu`, giá trị thu được là **`0`**.
- **Tràn trên xảy ra khi nào?** Khi kết quả của phép toán vượt quá giá trị lớn nhất mà kiểu dữ liệu có thể biểu diễn (`32767` với `short int`, `65535` với `unsigned short int`).

---

## Yêu cầu 2: Tràn dưới (Integer Underflow)

> **Chỉ dẫn chữ đỏ trong tài liệu (trang 4):**  
> *"Gán `a = 0x8000`, `b = 0x0000` và in kết quả của các phép trừ đi 1 như bên dưới."*

### Ảnh minh họa kết quả chạy thực tế
![Kết quả chạy tràn dưới Yêu cầu 2](images/yc2_underflow.png)

```text
0x8000 - 1 = -32768 - 1 = 32767 (0x7fff)
0x0 - 1 = 0 - 1 = 65535 (0xffff)
```

### Trả lời & giải thích
- **Trường hợp 1 — Số nguyên có dấu (`short int a = 0x8000`):**
  - `0x8000` là giá trị nhỏ nhất của `short int`, tương ứng **`-32768`** (`1000 0000 0000 0000`).
  - Khi trừ đi `1`: `1000 0000 0000 0000 - 1 = 0111 1111 1111 1111` (`0x7fff`).
  - Bit dấu chuyển từ `1` sang `0`, nên theo `%hd` giá trị quay vòng thành **`32767`**.
- **Trường hợp 2 — Số nguyên không dấu (`unsigned short int b = 0x0000`):**
  - `0x0000` là giá trị nhỏ nhất của `unsigned short int`, tương ứng **`0`** (`0000 0000 0000 0000`).
  - Khi trừ đi `1`, phép trừ mượn 1 từ bit thứ 17 (modulo $2^{16}$) nên thu được `1111 1111 1111 1111` (`0xffff`). Với `%hu`, giá trị thu được là **`65535`**.
- **Tràn dưới xảy ra khi nào?** Khi kết quả phép toán nhỏ hơn giá trị nhỏ nhất mà kiểu dữ liệu có thể biểu diễn (`-32768` với `short int`, `0` với `unsigned short int`).

---

## Yêu cầu 3: Khai thác tràn số nguyên `malloc-overflow`

### Ảnh minh họa debug bằng GDB (Bước 1: `data_len = 8` và Bước 2: `data_len = -1`)
![Debug malloc-overflow với GDB](images/yc3_malloc_overflow_gdb.png)

### Kết quả kiểm chứng theo từng bước
1. **Bước 1 (`data_len = 8`):**
   - `malloc(len)` nhận kích thước `8 + 0x10 = 24` bytes (`0x18`).
   - `read(0, buf, data_len)` nhận độ dài đọc `8` bytes (`0x8`).
2. **Bước 2 (`data_len = -1`):**
   - **Với binary 32-bit (theo đề bài):**
     - `malloc()` sẽ hiểu cần cấp phát **`15` bytes** (`0xf`).
     - `read()` sẽ đọc chuỗi có giới hạn là **`4294967295` bytes** (`0xffffffff`).
   - *(Ghi chú khi debug kiểm chứng thực tế trên môi trường Ubuntu 64-bit: `malloc` vẫn cấp phát `15` bytes (`0xf`), còn `read` nhận `18446744073709551615` bytes (`0xffffffffffffffff`) do `size_t` trên 64-bit dài 8 byte và lệnh `movsxd` mở rộng dấu `-1`).*

### Giải thích nguyên nhân
1. Khi nhập `-1` vào biến có dấu `int data_len`, giá trị nhị phân 32-bit bù 2 lưu trong bộ nhớ là `0xffffffff`.
2. Phép tính `len = data_len + header_len` cho `len = -1 + 16 = 15` (`0x0f`). Do `15` là số dương, `malloc(len)` nhận `size_t = 15` và chỉ cấp phát **15 bytes** trên heap.
3. Tuy nhiên, tham số thứ 3 (`nbytes`) của `read(0, buf, data_len)` có kiểu **`size_t` (số nguyên không dấu)**. Khi truyền `int data_len = -1` (`0xffffffff`), trình biên dịch thực hiện ép kiểu ngầm từ có dấu sang không dấu: trên kiến trúc 32-bit, `0xffffffff` được hiểu là **`4294967295`** ($2^{32} - 1 \approx 4\text{ GB}$).
4. Kết quả: Vùng đệm `buf` chỉ có 15 bytes nhưng `read()` cho phép ghi tới `4294967295` bytes $\rightarrow$ gây lỗi **Heap-based Buffer Overflow**.

---

## Yêu cầu 4: Khai thác tràn ép kiểu `cast-overflow`

> **Chỉ dẫn chữ đỏ trong tài liệu (trang 7):**  
> *"Hãy tìm nhiều trường hợp nhất có thể!"*

### Ảnh minh họa kết quả chạy thực tế nhiều trường hợp
![Kết quả chạy cast-overflow với nhiều giá trị](images/yc4_cast_overflow.png)

### Giải thích cơ chế cắt bit (`long int` $\rightarrow$ `int`)
- Trong `main()`, biến `a` có kiểu `long int` (64-bit / 8 byte), còn hàm `check(int n)` nhận tham số kiểu `int` (32-bit / 4 byte).
- Câu lệnh `if (a == 0)` kiểm tra toàn bộ **64 bit** của `a`. Để vào được nhánh `else check(a)`, bắt buộc `a != 0`.
- Khi truyền `a` làm đối số cho `check(a)`, giá trị 64-bit bị ép kiểu thu hẹp xuống 32-bit (`long` $\rightarrow$ `int`): **32 bit cao bị cắt bỏ**, chương trình chỉ giữ lại **32 bit thấp** (thanh ghi `edi` trích từ `rdi`).
- Do đó, để `a != 0` nhưng `n = (int)a == 0` (in ra `"OK! Cast overflow done"`), giá trị `a` phải có:
  - **32 bit thấp bằng `0x00000000`**
  - **32 bit cao khác `0x00000000`**

### Tập hợp tất cả các trường hợp hợp lệ (Công thức tổng quát)
Mọi số nguyên 64-bit có dấu thỏa mãn dạng sau đều khai thác thành công (tổng cộng có **$2^{32} - 2 = 4\,294\,967\,294$ trường hợp**):

$$a = k \times 2^{32} = k \times 4294967296 \quad \text{với } k \in \mathbb{Z} \setminus \{0\},\; -2^{31} \le k \le 2^{31}-1$$

*(Hoặc trong khoảng 64-bit có dấu: mọi bội số khác 0 của $4294967296$ nằm trong đoạn `[-9223372036854775808, 9223372032559808512]`)*

### Bảng các trường hợp tiêu biểu đã chạy kiểm chứng
| Nhóm trường hợp | Hệ số $k$ | Giá trị `a` (Thập phân) | Biểu diễn Hex (64-bit) | 32 bit thấp (`(int)a`) | Kết quả |
|---|---:|---:|---|---:|---|
| Đối chứng (= 0) | `0` | `0` | `0x0000000000000000` | `0x00000000` | `Bad` |
| Đối chứng (≠ 0, bit thấp ≠ 0) | — | `1` | `0x0000000000000001` | `0x00000001` | `Oops...` |
| Số dương nhỏ nhất | `1` | `4294967296` | `0x0000000100000000` | `0x00000000` | `OK! Cast overflow done` |
| Bội số dương | `2` | `8589934592` | `0x0000000200000000` | `0x00000000` | `OK! Cast overflow done` |
| Bội số dương | `3` | `12884901888` | `0x0000000300000000` | `0x00000000` | `OK! Cast overflow done` |
| Số âm lớn nhất | `-1` | `-4294967296` | `0xffffffff00000000` | `0x00000000` | `OK! Cast overflow done` |
| Bội số âm | `-2` | `-8589934592` | `0xfffffffe00000000` | `0x00000000` | `OK! Cast overflow done` |
| Pattern hex dương | `0x12345678` | `1311768464867721216` | `0x1234567800000000` | `0x00000000` | `OK! Cast overflow done` |
| Pattern hex âm | `-559038737` | `-2401053092612145152` | `0xdeadbeef00000000` | `0x00000000` | `OK! Cast overflow done` |
| Biên dương lớn nhất | `2147483647` | `9223372032559808512` | `0x7fffffff00000000` | `0x00000000` | `OK! Cast overflow done` |
| Biên âm nhỏ nhất (`LONG_MIN`) | `-2147483648` | `-9223372036854775808` | `0x8000000000000000` | `0x00000000` | `OK! Cast overflow done` |
