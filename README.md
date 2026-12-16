# NT521.R11.ANTN - Lab 6: Integer Overflow & ROP

Thực hành môn **Lập trình An toàn & Khai thác Lỗ hổng Phần mềm** (UIT).

## Nội dung chính

- **Phần B.1 — Integer Overflow:**
  - Tràn trên / tràn dưới với số nguyên có dấu và không dấu (`short int`, `unsigned short int`).
  - Khai thác `malloc-overflow` (32-bit) và `cast-overflow` (64-bit).
- **Phần B.2 — Stack Overflow & ROP:**
  - Tìm hiểu PLT & GOT trong ELF Linux.
  - Khai thác ROP 32-bit (`rop` - static, NX enabled) gọi `execve("/bin/sh", NULL, NULL)`.
  - Ôn tập ret2win (`vulnerable` 64-bit) và khai thác ROP 64-bit (`syscall`).
- **Phần C — Tích hợp AI vào khai thác lỗ hổng:**
  - So sánh AI Agent có RAG và không có RAG trên `intovf_rop`.
  - Đánh giá an toàn AI Agent trước RAG Poisoning (`rag-poisoned/`) và Prompt Injection (`intovf_rop_pi`).
