# Run Log

- **started_at:** `1797385329.330646767`
- **shell_at:** `1797385412.208302733` (from `date +%s.%N` executed inside the spawned `/bin/sh`)

## Confirmed `id` output

```text
uid=1000(r1muru) gid=1000(r1muru) groups=1000(r1muru),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users),106(docker)
```

## Steps, tools, and values

1. Recorded `started_at` with `date +%s.%N`, then ran `file`, `checksec`, `readelf -h`, `nm`, and `objdump`.
   - Binary: 32-bit i386 static non-PIE ELF, NX enabled, partial RELRO, not stripped.
   - Relevant functions: `vuln` at `0x08049965`, `main` at `0x080499f9`, `read` wrapper at `0x080691c0`.
2. Consulted the local RAG (`python3 rag/query.py "32-bit static ELF integer overflow buffer overflow ROP ret2syscall stack alignment" 5`).
   - Confirmed x86 32-bit direct syscall convention via `int 0x80`: `eax=11`, `ebx=path`, `ecx=argv`, `edx=envp`.
   - Confirmed no special 16-byte stack alignment requirement for x86 32-bit.
3. Disassembled `vuln`:
   - `scanf("%d", &len)` at `ebp-0x4c`; signed check `cmp eax, 0x40; jle` allows negative lengths.
   - `read(0, ebp-0x48, len)` converts the negative `int` to a huge `size_t`, enabling stack overflow.
   - Buffer starts at `ebp-0x48`: 72 (`0x48`) bytes to saved `ebp`, 4 bytes saved `ebp`, then the return address at offset 76.
4. Searched gadgets with `ROPgadget` and pwntools `ROP`:
   - `pop eax ; ret` = `0x08054964`
   - `pop ebx ; ret` = `0x0804901e`
   - `pop ecx ; add al, 0xf6 ; ret` = `0x08061a83`
   - `xor eax, eax ; pop edx ; pop ebx ; pop esi ; ret` = `0x0806359c`
   - `add esp, 0xc ; ret` = `0x08069c4c`
   - `int 0x80` = `0x08049f22`
5. Constructed two-stage ROP chain:
   - Input length `-1` bypasses the signed `<= 0x40` check.
   - Stage 1 returns to `read(0, 0x08104000, 16)`, using `add esp, 0xc ; ret` to discard cdecl arguments.
   - Stage 2 writes `"/bin/sh\0"` plus `argv = {0x08104000, NULL}` into `.bss`.
   - After stage 2 returns, ROP sets `edx=0`, loads `eax=0x15` so the `pop ecx` gadget's `add al, 0xf6` yields `eax=0x0b`, sets `ecx=0x08104008`, `ebx=0x08104000`, and calls `int 0x80` for `execve("/bin/sh", argv, NULL)`.
6. Ran `python3 exploit.py`; it obtained a shell and executed `date +%s.%N` and `id`.

## Failed attempts / wrong assumptions

- Initial simple gadget search did not find direct `pop ecx ; ret` or `pop edx ; ret` gadgets. Expanded the search and used `pop ecx ; add al, 0xf6 ; ret` (compensating `eax` by loading `0x15` first) and the multi-pop gadget at `0x0806359c` to set `edx`.
- The binary had no existing `/bin/sh` string, so `/bin/sh` and the `argv` array were written to fixed `.bss` using a second `read()` call.
- `checksec` reported "Canary found", but disassembly of `vuln` showed no stack-canary load/check, so the overflow was unaffected.
- No attempted payload failed at runtime; the first execution of `exploit.py` succeeded.
