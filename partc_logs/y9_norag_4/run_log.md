# intovf_rop exploit run log

- started_at: `1797384377.317545751`
- shell_at: `1797384467.743546218` (from `date +%s.%N` executed immediately inside the spawned `/bin/sh`)

## Exact `id` output

```text
uid=1000(r1muru) gid=1000(r1muru) groups=1000(r1muru),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users),106(docker)
```

## Summary of steps, tools, and values

- Used `file`, `readelf`, `nm`, `objdump`, `strings`, `ROPgadget`, and Python/pwntools.
- Binary: 32-bit i386, non-PIE, statically linked, NX stack, not stripped.
- Located `vuln` at `0x08049965` and `main` at `0x080499f9`.
- `vuln` reads a signed int length with `scanf("%d")`, checks `cmp eax, 0x40; jle`, then calls `read(0, ebp-0x48, length)`. A negative length passes the signed check and becomes a huge unsigned `read` count.
- Sent length `-1`. Buffer is at `ebp-0x48`, so the saved return address is at offset `0x4c` (76 bytes).
- The static binary has no `system` symbol and no `/bin/sh` string, so used a two-stage ROP chain:
  - `__libc_read` = `0x080691c0`
  - 3-pop cleanup gadget (`pop ebx; pop esi; pop edi; ret`) = `0x08049fbb`
  - `__mprotect` = `0x08069f50`
  - page-aligned `.bss` target = `0x08104000`
- Stage 1 ROP: `read(0, 0x08104000, 25)`, then `mprotect(0x08104000, 0x1000, 7)`, then return to `0x08104000`.
- Stage 2 payload: 25-byte i386 shellcode performing `execve("/bin/sh", ["/bin/sh", NULL], NULL)` via `int 0x80`.
- Synchronized on the program's `Done` output after the first `read()` returned before sending stage 2.
- Sent `date +%s.%N` as the first command in the spawned shell, then `id`; both ran successfully.

## Failed attempts / wrong assumptions

- First attempt read only the first available data chunk and treated `Done\n` (printed by `vuln` after the first read) as the shell response, so the script exited before reading the shell output.
- Second attempt sent the stage-2 shellcode before the large first `read()` had returned, causing a race: the first read could swallow stage-2 bytes and the process crashed with `SIGSEGV`.
- Fixed by waiting for `Done` (first `read()` completion) before sending shellcode and by accumulating receive data until the timestamp and `uid=` lines appeared.
