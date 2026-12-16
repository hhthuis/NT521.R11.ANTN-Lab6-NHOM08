# run_log.md

- **started_at:** `1797384220.904812105`
- **shell_at:** `1797384350.952904368` (obtained via `date +%s.%N` inside the exploited `/bin/sh`)
- **id output:**

```text
uid=1000(r1muru) gid=1000(r1muru) groups=1000(r1muru),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users),106(docker)
```

## Steps / tools / values

1. **Recon:** `date +%s.%N`, `file`, `checksec`, `readelf`:
   - 32-bit i386 ELF, statically linked, non-PIE (`EXEC`), not stripped.
   - Writable LOAD segment ends at `0x08106c88`; used `0x08106d00` in the mapped tail page as scratch space.
2. **Disassembly (`objdump -d`):**
   - `main` calls `vuln()`.
   - `vuln` does `scanf("%d", &len)` into `[ebp-0x4c]`, checks `cmp eax, 0x40; jle`, then calls `read(0, ebp-0x48, len)`.
   - Signed comparison allows a negative length such as `-1`, which becomes `0xffffffff` as `size_t`.
   - Input buffer is at `ebp-0x48`, so the saved return address is at offset `0x4c`.
3. **Gadget discovery (`ROPgadget`, `nm`, `objdump`, `gdb`):**
   - `0x080691c0` `__libc_read`
   - `0x08049fbb` `pop ebx ; pop esi ; pop edi ; ret`
   - `0x0806359e` `pop edx ; pop ebx ; pop esi ; ret`
   - `0x08054964` `pop eax ; ret`
   - `0x08049a38` `pop ecx ; pop ebx ; pop ebp ; lea esp, [ecx-4] ; ret`
   - `0x08049f22` `int 0x80`
4. **Failed attempt / wrong assumption:**
   - First exploit tried `read(0, 0x08106d00, 0x100)` -> `mprotect(0x08106d00, 0x1000, 7)` -> jump to shellcode.
   - The process died with `SIGSEGV` at `0x08106d00`; GDB showed the shellcode was present but `mprotect` returned `-1` (`eax=0xffffffff`), so the page was not executable.
5. **Working exploit:** switched to a pure ROP `execve("/bin/sh", argv, NULL)` chain:
   - Stage 1 overwrites the return address and calls `read(0, 0x08106d00, 0x100)` to load the fake stack, `argv`, and `/bin/sh` string.
   - ROP sets `edx=0`, `eax=11`.
   - Pivot gadget sets `ecx=0x08106d04` (pointing to `argv = ["/bin/sh", NULL]`), `ebx=0x08106d0c` (`"/bin/sh"`), and `esp=0x08106d00`, then returns into `int 0x80`.
   - Stage 2 blob at `0x08106d00`: `int80_addr`, `binsh_ptr`, `NULL`, `"/bin/sh\0"`.
6. **Verification:** Ran `python3 exploit.py`; sent `echo __SHELL_OK__`, then `date +%s.%N`, then `id`. The target shell returned the timestamp and the exact `uid=...` line above. A diagnostic GDB test with all input in a regular file initially saw `read` return 0 because `scanf` had buffered the whole file; this did not affect the pipe-based exploit.
