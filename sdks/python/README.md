# b4n1-enc Python SDK

Seal one file with a passphrase and open it anywhere: thin Python wrapper around
the `b4n1-enc` binary. Argon2id + XChaCha20-Poly1305, zstd before encryption,
framed so a large file never sits in memory.

## Install

```bash
pip install b4n1-enc
```

## Quick start

```python
from b4n1enc import EncClient

client = EncClient(passphrase="a long phrase you will not forget")
client.seal("informe.pdf")            # -> informe.pdf.b4n1enc
client.open("informe.pdf.b4n1enc")    # -> informe.pdf
print(client.inspect("informe.pdf.b4n1enc", json_output=True))
```

The passphrase is never an argument: the wrapper puts it in the child's
environment. Pass `passphrase_file=` (mode 0600) for unattended runs.

## What you get

| Call | Purpose |
|---|---|
| `seal(input, out, force=False)` | Compress (zstd) then encrypt one file |
| `open(input, out, force=False)` | Decrypt and decompress; wrong phrase is refused |
| `inspect(path, json_output=False)` | Header/KDF/frames without a passphrase |
| `demo()` | Offline proof with numbers for this machine |
| `docs(section)` | Bundled manual, no network |
| `version()` / `licenses()` | Engine banner and full license text |

## Override the engine

```bash
B4N1_ENC_BIN=/opt/b4n1-enc python app.py
```

## CLI

```bash
python -m b4n1enc --help
python -m b4n1enc install
```

## License

Business Source License 1.1 (BUSL-1.1). See LICENSE and EULA.txt.
