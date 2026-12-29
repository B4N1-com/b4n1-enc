# b4n1-enc

Seal a file with a passphrase so it can be committed, copied or mailed; open it
on any machine, in any language, with the same passphrase. One binary, no vault,
no daemon, no network.

## quickstart

```bash
export B4N1_ENC_PASSPHRASE='a long phrase you will not forget'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc
```

The passphrase is never an argument: `/proc/<pid>/cmdline` is readable by every
user on the machine. Use the environment, `B4N1_ENC_PASSPHRASE_FILE` (mode 0600)
or the terminal prompt.

## the file format

```text
header v2: "B4N1ENC\x02" | m_kib u32 | t u32 | p u8 | salt[16]
           | base_nonce[24] | frame_size u32 | compression u8
header v1: "B4N1ENC\x01" | m_kib u32 | t u32 | p u8 | salt[16]
           | base_nonce[24] | frame_size u32
frame:     len u32 | ciphertext (len bytes, 16-byte tag included)
AAD:       header bytes | counter u64 | kind u8   (0 = data, 1 = end)
nonce:     base_nonce[0..16] | base_nonce[16..24] XOR counter
```

- **Compress, then encrypt.** On seal, each plaintext frame is zstd-compressed
  (`compression = 1`; `0` means none) and only then sealed. Compressing after
  encryption would save nothing (ciphertext is random) and sealing an
  uncompressed frame would leak its length and patterns. Because the header is
  part of every AAD, flipping `compression` breaks the tags. On open, the tag
  is verified first and the frame is decompressed after.
- **Older files still open.** A v1 header (`B4N1ENC\x01`) has no compression
  flag; it is read as `compression = 0` and never written again.
- **Argon2id** turns the passphrase into a 32-byte key. The cost (`m_kib`, `t`,
  `p`) and the 16-byte salt travel in the header, so an old file opens with the
  cost it was written with. A header weaker than the floor (19 MiB / 2 passes) is
  refused before any work is done.
- **XChaCha20-Poly1305** seals each frame. The tag is what makes tampering
  visible.
- **Framing** means a 10 GB file never has to fit in memory: 64 KiB of plaintext
  at a time.
- **The AAD binds position and kind**: reordering frames, dropping the tail,
  appending a frame or editing the header breaks a tag. A truncated file is
  reported as truncated, never as complete.
- **The header is plaintext on purpose.** It holds no secret: the salt and the
  cost must be readable to derive the key.

## opening it from another language

Everything needed is standard: `argon2id` + `xchacha20-poly1305` + `zstd`.

```python
# pip install argon2-cffi pynacl zstandard
import struct, argon2.low_level, nacl.bindings, zstandard
hdr = f.read(62)                       # 8+4+4+1+16+24+4+1 (v2)
assert hdr[:8] == b"B4N1ENC\x02"
m_kib, t, p = struct.unpack("<IIB", hdr[8:17]); salt = hdr[17:33]
base_nonce, frame = hdr[33:57], struct.unpack("<I", hdr[57:61])[0]
compression = hdr[61]                  # 0 = none, 1 = zstd
key = argon2.low_level.hash_secret_raw(b"phrase", salt, t, m_kib, p, 32,
                                       argon2.low_level.Type.ID)
# per frame: nonce = base_nonce[:16] + xor(base_nonce[16:], counter)
# aad  = hdr + struct.pack("<Q", counter) + b"\x00"
# pt   = nacl.bindings.crypto_aead_xchacha20poly1305_ietf_decrypt(ct, aad, nonce, key)
# plain = zstandard.ZstdDecompressor().decompress(pt, max_output_size=frame) if compression == 1 else pt
```

A v1 file (`B4N1ENC\x01`) reads a 61-byte header and has `compression = 0`.

## what it is not

- Not a vault: it keeps no names, no list, no rotation. That is `b4n1-secrets`.
- Not a transport: it does not talk to a network. That is `b4n1-net`.
- Not a backup policy: it seals what you give it. Where the sealed copy lives is
  your decision.
