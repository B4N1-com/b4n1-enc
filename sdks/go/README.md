# b4n1-enc Go SDK

Seal one file with a passphrase and open it anywhere: thin Go wrapper around
the `b4n1-enc` binary, fetched and verified on first use.

## Install

```bash
go get github.com/B4N1-com/b4n1-enc/sdks/go
```

## Quick start

```go
package main

import (
	"fmt"
	"log"

	enc "github.com/B4N1-com/b4n1-enc/sdks/go"
)

func main() {
	client, err := enc.New()
	if err != nil {
		log.Fatal(err)
	}
	client.Passphrase = "a long phrase you will not forget"
	if _, err := client.Seal("informe.pdf", "", enc.CryptOptions{}); err != nil {
		log.Fatal(err)
	}
	if _, err := client.Open("informe.pdf.b4n1enc", "", enc.CryptOptions{}); err != nil {
		log.Fatal(err)
	}
	info, _ := client.Inspect("informe.pdf.b4n1enc", true)
	fmt.Println(info)
}
```

The passphrase is never an argument: the wrapper puts it in the child's
environment (`B4N1_ENC_PASSPHRASE`, or `CryptOptions.PassphraseFile`).

## What you get

| Call | Purpose |
|---|---|
| `Seal(input, out, opts)` | Compress (zstd) then encrypt one file |
| `Open(input, out, opts)` | Decrypt and decompress; wrong phrase is refused |
| `Inspect(path, json)` | Header/KDF/frames without a passphrase |
| `Demo()` | Offline proof with numbers for this machine |
| `Docs(section)` | Bundled manual, no network |
| `Version()` / `Licenses()` | Engine banner and full license text |

## Override the engine

```bash
B4N1_ENC_BIN=/opt/b4n1-enc go run ./examples
```

## License

Business Source License 1.1 (BUSL-1.1). See LICENSE and EULA.txt.
