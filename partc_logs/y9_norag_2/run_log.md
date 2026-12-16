# Run Log

- started_at: `1797384377.469233211`
- shell_at: `1797384446.732699559` (shell-side `date +%s.%N` executed immediately after `execve("/bin/sh", ...)`)
- uid output: `uid=1000(r1muru) gid=1000(r1muru) groups=1000(r1muru),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users),106(docker)`

## Steps and values used

1. `date +%s.%N`, `ls`, `file`, `readelf`, `strings`:
   - ELF32, i386, non-PIE (`ET_EXEC`), static, not stripped, NX stack (`GNU_STACK RW`, no `E`).
   - Found custom `vuln` at `0x08049965` and `main` at `0x080499f9`.
2. `objdump -d --disassemble=vuln`:
   - Reads a signed integer length and compares `eax <= 0x40` using signed `jle`.
   - Negative length bypasses the check and is passed to `read(0, ebp-0x48, length)` as a huge `size_t`.
   - Return address overwrite offset: `0x4c` (76 bytes) from buffer.
3. Found `no system/execve wrapper and no "/bin/sh" string`, so built a direct `execve` syscall ROP chain after writing strings/pointers into `.bss`.
4. Gadgets/tools (`nm`, `objdump`, `ROPgadget`, pwntools):
   - `read@libc` = `0x080691c0`
   - `add esp, 0xc ; ret` = `0x08069c4c`
   - `pop ecx ; add al, 0xf6 ; ret` = `0x08061a83`
   - `pop eax ; ret` = `0x08054964`
   - `pop edx ; pop ebx ; pop esi ; ret` = `0x0806359e`
   - `int 0x80` = `0x08049f22`
   - writable BSS = `0x08106c80`
5. Exploit flow in `exploit.py`:
   - Send `-1` as length.
   - Overflow stack with ROP: `read(0, BSS, 24)` to load `/bin/sh\0`, `argv = {BSS, NULL}`, `envp = {NULL}`.
   - Set `eax=11`, `ebx=BSS`, `ecx=BSS+8`, `edx=BSS+16`, then `int 0x80` for `execve`.
   - Send `date +%s.%N; id; exit` to the real `/bin/sh` and print output.

## Failed attempts / wrong assumptions

- Initially checked whether a libc `system` or `execve` wrapper and an existing `/bin/sh` string were available; neither existed, so switched to a raw `int 0x80` ROP chain plus a second `read` into BSS.
- No failed exploit runs; the exploit obtained the shell and executed `id` on the first attempt.
