# b4n1-enc Ruby SDK

Seal one file with a passphrase and open it anywhere: thin Ruby wrapper around
the `b4n1-enc` binary. Argon2id + XChaCha20-Poly1305, zstd before encryption,
framed so a large file never sits in memory.

## Install

```bash
gem install b4n1-enc
```

## Quick start

```ruby
require "b4n1enc"

client = B4n1Enc::Client.new(passphrase: "a long phrase you will not forget")
client.seal("informe.pdf")            # -> informe.pdf.b4n1enc
client.open("informe.pdf.b4n1enc")    # -> informe.pdf
puts client.inspect("informe.pdf.b4n1enc", json: true)
```

The passphrase is never an argument: the wrapper puts it in the child's
environment. Pass `passphrase_file:` (mode 0600) for unattended runs.

## What you get

| Call | Purpose |
|---|---|
| `seal(input, out, force:)` | Compress (zstd) then encrypt one file |
| `open(input, out, force:)` | Decrypt and decompress; wrong phrase is refused |
| `inspect(path, json:)` | Header/KDF/frames without a passphrase |
| `demo` | Offline proof with numbers for this machine |
| `docs(section:)` | Bundled manual, no network |
| `version` / `licenses` | Engine banner and full license text |

## Override the engine

```bash
B4N1_ENC_BIN=/opt/b4n1-enc ruby app.rb
```

## License

Business Source License 1.1 (BUSL-1.1). See LICENSE and EULA.txt.
