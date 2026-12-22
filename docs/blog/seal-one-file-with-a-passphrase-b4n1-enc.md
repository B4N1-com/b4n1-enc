---
title: "Seal One File With a Passphrase and Open It Anywhere — b4n1-enc"
slug: seal-one-file-with-a-passphrase-b4n1-enc
summary: "b4n1-enc compresses and encrypts one file with Argon2id and XChaCha20-Poly1305 in 64 KiB frames. A real run installed the Python SDK (pip install b4n1-enc), sealed a 1,500-byte text file into 134 bytes with a 62-byte header, opened it byte-identical with the same phrase, and refused a wrong passphrase and a one-byte edit with exit 1 while writing no output file."
language: en
author: b4n1
status: published
date_posted: 2026-12-22
tags: [b4n1-enc, encryption, argon2id, zstd, file-format, python]
---

# Seal One File With a Passphrase and Open It Anywhere

Sometimes you do not need a vault or a secure channel. You need to send one file and make sure only the person holding a phrase can read it. `b4n1-enc` does exactly that.

```bash
pip install b4n1-enc
```

The package is a thin client over a precompiled engine for your platform. It resolves the engine and checks its SHA-256. One engine, seven language wrappers, no daemon, no network. The passphrase is never an argument (process arguments are readable by other users); the wrapper passes it in the child environment, or you use a `0600` phrase file.

## Seal a document, inspect it, open it back

```bash
BIN=$(python -c "from b4n1enc import get_b4n1enc_binary; print(get_b4n1enc_binary())")
printf 'hello b4n1-enc %.0s' {1..100} > secret.txt
export B4N1_ENC_PASSPHRASE='a long demo passphrase 123'

"$BIN" seal secret.txt
"$BIN" inspect secret.txt.b4n1enc --json
"$BIN" open secret.txt.b4n1enc restored.txt
```

Real output from this machine:

```text
seal: secret.txt -> secret.txt.b4n1enc (134 bytes)
kdf: argon2id m=64 MiB t=3 p=4
compression: zstd (applied before encryption)
{"file":"secret.txt.b4n1enc","magic":"B4N1ENC2","kdf":{"algo":"argon2id","m_kib":65536,"t":3,"p":4},"compression":"zstd","frame_size":65536,"frames":2,"header_bytes":62,"sealed_bytes":134}
open: secret.txt.b4n1enc -> restored.txt (1500 bytes)
```

The 1,500-byte file sealed into **134 bytes**: two 64 KiB frames, zstd compression before encryption, Argon2id with 64 MiB of memory and three passes, XChaCha20-Poly1305 for the payload. `cmp` showed the restored file is identical to the original, byte for byte.

`inspect` needs no passphrase. It reports the header, the key-derivation cost and the frame layout, so the recipient can see what they are opening before typing anything. `open` without an explicit output name writes the name without the `.b4n1enc` suffix.

## A wrong phrase and a one-byte edit are both refused

Nothing is written before the passphrase is proven, so a wrong phrase cannot destroy the destination. A cut or edited file fails the same authentication tags:

```bash
set +e
B4N1_ENC_PASSPHRASE='wrong passphrase 12345' "$BIN" open secret.txt.b4n1enc wrong.txt
echo "wrong passphrase exit: $?"

cp secret.txt.b4n1enc tampered.b4n1enc
python3 -c "b=bytearray(open('tampered.b4n1enc','rb').read()); b[-1]^=1; open('tampered.b4n1enc','wb').write(b)"
"$BIN" open tampered.b4n1enc tampered.txt
echo "tampered exit: $?"
set -e
```

Real output from this machine (no `wrong.txt` or `tampered.txt` was created):

```text
urn:b4n1:error:crypto:wrong-passphrase — the passphrase does not open this file (or it was modified)
wrong passphrase exit: 1
urn:b4n1:error:crypto:wrong-passphrase — the passphrase does not open this file (or it was modified)
tampered exit: 1
```

## The exact steps to copy

Install the SDK, seal a text file, inspect it, open it, then prove that a wrong passphrase and an edited file both exit `1` and leave no output:

```bash
set -e

python3 -m venv .venv && . .venv/bin/activate
pip install --quiet b4n1-enc

BIN=$(python -c "from b4n1enc import get_b4n1enc_binary; print(get_b4n1enc_binary())")
rm -rf secret.txt secret.txt.b4n1enc restored.txt wrong.txt tampered.b4n1enc tampered.txt
printf 'hello b4n1-enc %.0s' {1..100} > secret.txt
export B4N1_ENC_PASSPHRASE='a long demo passphrase 123'

"$BIN" seal secret.txt
"$BIN" inspect secret.txt.b4n1enc --json
"$BIN" open secret.txt.b4n1enc restored.txt
cmp secret.txt restored.txt && echo "round trip: identical"

set +e
B4N1_ENC_PASSPHRASE='wrong passphrase 12345' "$BIN" open secret.txt.b4n1enc wrong.txt
code=$?
set -e
echo "wrong passphrase exit: $code"

cp secret.txt.b4n1enc tampered.b4n1enc
python3 -c "b=bytearray(open('tampered.b4n1enc','rb').read()); b[-1]^=1; open('tampered.b4n1enc','wb').write(b)"
set +e
"$BIN" open tampered.b4n1enc tampered.txt
code=$?
set -e
echo "tampered exit: $code"

test ! -e wrong.txt && test ! -e tampered.txt && echo "no output on refusal"
```

What this run printed on this machine (exit code `0`):

```text
seal: secret.txt -> secret.txt.b4n1enc (134 bytes)
kdf: argon2id m=64 MiB t=3 p=4
compression: zstd (applied before encryption)
{"file":"secret.txt.b4n1enc","magic":"B4N1ENC2","kdf":{"algo":"argon2id","m_kib":65536,"t":3,"p":4},"compression":"zstd","frame_size":65536,"frames":2,"header_bytes":62,"sealed_bytes":134}
open: secret.txt.b4n1enc -> restored.txt (1500 bytes)
round trip: identical
urn:b4n1:error:crypto:wrong-passphrase — the passphrase does not open this file (or it was modified)
wrong passphrase exit: 1
urn:b4n1:error:crypto:wrong-passphrase — the passphrase does not open this file (or it was modified)
tampered exit: 1
no output on refusal
```

## Why it is better

- **Compress first, encrypt second.** Compressing ciphertext saves nothing; encrypting uncompressed data leaks its length. `b4n1-enc` compresses each frame with zstd and only then seals it, and the compression flag lives inside the authenticated header so flipping it breaks the tags.
- **Big files do not sit in memory.** The file is framed in 64 KiB blocks, so a 10 GB file streams through without loading it.
- **Honest on failure.** A cut, edited or reordered file is rejected by the authentication tags. Nothing is written before the passphrase is proven, so a wrong phrase cannot destroy the destination.
- **A documented format.** The manual includes a snippet that opens the same file with standard `argon2id`, `xchacha20-poly1305` and `zstd`. A format only one program can read is not a format.
- **It stays in its lane.** It is not a vault (that is `b4n1-secrets`) and not a transport (that is `b4n1-net`). It seals one file.
- **Seven SDKs, one engine.** Python, Node.js, Ruby, PHP, Java, C# and Go.

## How to check it yourself

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install b4n1-enc
python -c "from b4n1enc import get_b4n1enc_binary; print(get_b4n1enc_binary())"
```

What to expect: the printed path is the resolved engine. The copy block above finishes with `round trip: identical`, two exit codes of `1`, and `no output on refusal`. The engine also carries a one-click offline demo that measures seal/open on your machine:

```bash
"$BIN" demo
```

Real output from this machine (`b4n1 enc v0.2.1`, exit code `0`):

```text
1. se sella una carta de 4640 bytes        -> 179 bytes (1215 ms)
2. compresión (flag en la cabecera)    -> zstd, más pequeño que el original (zstd ANTES de cifrar)
3. ¿se lee el texto dentro?             -> no
4. se abre con la misma frase          -> idéntica, byte a byte (1207 ms)
5. se abre con una frase equivocada    -> rechazada

demo: TODO OK (compression flag: zstd)
```

The manual ships inside the engine and works offline:

```bash
"$BIN" docs --list
"$BIN" docs --section quickstart
```

Exit codes: `0` ok, `1` refused (wrong passphrase or damaged file), `2` usage.

The full manual lives at [b4n1-com.github.io/b4n1-enc](https://b4n1-com.github.io/b4n1-enc/).

## License

Business Source License 1.1 (BUSL-1.1) plus an EULA for the engine binary. Terms at [b4n1.com/licensing](https://b4n1.com/licensing).
