# b4n1-enc C# SDK

Seal one file with a passphrase and open it anywhere: thin .NET wrapper around
the `b4n1-enc` binary, fetched and verified on first use.

## Install

```bash
dotnet add package b4n1-enc
```

## Quick start

```csharp
using B4n1Enc;

var client = new EncClient(null, "a long phrase you will not forget");
client.Seal("informe.pdf");
client.Open("informe.pdf.b4n1enc");
Console.WriteLine(client.Inspect("informe.pdf.b4n1enc", json: true));
```

The passphrase is never an argument: the wrapper puts it in the child's
environment. Pass a passphrase file (mode 0600) as the third argument.

## What you get

| Call | Purpose |
|---|---|
| `Seal(input, out, force, ...)` | Compress (zstd) then encrypt one file |
| `Open(input, out, force, ...)` | Decrypt and decompress; wrong phrase is refused |
| `Inspect(path, json)` | Header/KDF/frames without a passphrase |
| `Demo()` | Offline proof with numbers for this machine |
| `Docs(section)` | Bundled manual, no network |
| `Version()` / `Licenses()` | Engine banner and full license text |

## Override the engine

```bash
B4N1_ENC_BIN=/opt/b4n1-enc dotnet run
```

## License

Business Source License 1.1 (BUSL-1.1). See LICENSE and EULA.txt.
