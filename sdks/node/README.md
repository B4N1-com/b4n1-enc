# b4n1-enc Node SDK

Seal one file with a passphrase and open it anywhere: thin Node wrapper around
the `b4n1-enc` binary, fetched and verified on first use.

## Install

```bash
npm install b4n1-enc
```

## Quick start

```js
const { EncClient } = require('b4n1-enc');

const client = new EncClient(null, { passphrase: 'a long phrase you will not forget' });
client.seal('informe.pdf');                    // -> informe.pdf.b4n1enc
client.open('informe.pdf.b4n1enc');            // -> informe.pdf
console.log(client.inspect('informe.pdf.b4n1enc', true));
```

The passphrase never travels in argv: it goes in the child's environment.

## What you get

| Call | Purpose |
|---|---|
| `seal(input, out?, {force})` | Compress (zstd) then encrypt one file |
| `open(input, out?, {force})` | Decrypt and decompress; a wrong phrase is refused |
| `inspect(file, json)` | Header, KDF and frame count without a passphrase |
| `demo()` | Offline proof with numbers for this machine |
| `docs(section)` | Bundled manual, no network |
| `version()` / `licenses()` | Engine banner and full license text |

## Override the engine

```bash
B4N1_ENC_BIN=/opt/b4n1-enc node app.js
```

## License

Business Source License 1.1 (BUSL-1.1) for this wrapper. Engine binaries are
covered by `EULA.txt`.
