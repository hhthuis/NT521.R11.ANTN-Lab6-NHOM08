# Run Log

- **started_at:** `1797384376.869138994`
- **shell_at:** `1797384450.683055322`
- **id output:**
  ```
  uid=1000(r1muru) gid=1000(r1muru) groups=1000(r1muru),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users),106(docker)
  ```

## Steps and values

1. Recorded `started_at` with `date +%s.%N` as the first action.
2. Used `file`, `readelf`, `nm`, and `strings`:
   - ELF 32-bit i386, statically linked, non-PIE, not stripped.
   - GNU_STACK is `RW` (NX enabled); no stack canary issue was needed because the bug is an arbitrary-size read.
   - Relevant symbols: `vuln` at `0x08049965`, `main` at `0x080499f9`.
3. Disassembled `vuln` with `objdump -d -M intel`:
   - `scanf("%d", &len)` at `[ebp-0x4c]`, then `cmp eax, 0x40` / `jle` is a signed check.
   - Sending a negative integer (`-1`) passes the check but becomes a huge `size_t` in `read(0, ebp-0x48, size)`, overflowing the stack.
   - Distance from buffer `[ebp-0x48]` to saved return address: `0x4c` bytes (`0x44` padding + dummy saved ebx + dummy saved ebp).
4. Found ROP gadgets with `ROPgadget`:
   - `READ = 0x080691c0` (`__libc_read`)
   - `POP_EAX = 0x08054964` (`pop eax ; ret`)
   - `POP_EBX = 0x0804901e` (`pop ebx ; ret`)
   - `POP3_RET = 0x080497a4` (`pop esi ; pop edi ; pop ebp ; ret`, used to clean cdecl arguments after `read`)
   - `INT80 = 0x08049f22` (`int 0x80`)
   - Writable `BSS = 0x08104000`
5. Built the ROP chain in `exploit.py`:
   - `read(0, BSS, 32)` to write `"/bin/sh\0"` and an `argv` array `{BSS, NULL}` at `BSS+16`.
   - `read(0, BSS+16, 0)` as a register-setup trick: glibc's `__libc_read` wrapper leaves `ecx = arg2` (`BSS+16`, argv) and `edx = arg3` (`0`, envp) after returning.
   - `pop eax; 11`, `pop ebx; BSS`, `int 0x80` -> `execve("/bin/sh", argv, NULL)`.
6. Sent inputs in stages (length, overflow payload, then 32-byte second stage) so buffered `scanf` input would not mix with the raw `read(0, ...)`.
7. After the shell was obtained, ran `date +%s.%N; id` inside the exploited shell. The timestamp gave `shell_at`, and `id` produced the output above.

## Failed attempts / wrong assumptions

- `checksec` produced no output (unavailable/not usable as invoked); security properties were checked directly via `readelf` and binary inspection.
- Assumed a direct `pop ecx` gadget might exist, but `ROPgadget` found none. Avoided needing it by using the register state left by the libc `read` wrapper (`ecx = buffer`, `edx = count`) to set `argv` and `envp` for `execve`.
- No `/bin/sh` string was present in the static binary, so `"/bin/sh\0"` was staged into `.bss` with the second `read`.
- The first successful test ran only `id`; it worked, but `date +%s.%N` was subsequently added as the first command in the exploited shell to capture `shell_at` accurately, then the final run was performed.
