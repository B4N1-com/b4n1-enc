# b4n1-enc Java SDK

Seal one file with a passphrase and open it anywhere: thin Java wrapper around
the `b4n1-enc` binary, fetched and verified on first use.

## Install

```xml
<dependency>
  <groupId>com.b4n1</groupId>
  <artifactId>b4n1-enc</artifactId>
  <version>0.2.0</version>
</dependency>
```

## Quick start

```java
import com.b4n1.enc.EncClient;

public class App {
    public static void main(String[] args) {
        EncClient client = new EncClient(null, "a long phrase you will not forget", null);
        client.seal("informe.pdf", null, false, null, null);
        client.open("informe.pdf.b4n1enc", null, false, null, null);
        System.out.println(client.inspect("informe.pdf.b4n1enc", true));
    }
}
```

The passphrase is never an argument: the wrapper puts it in the child's
environment. Pass a passphrase file (mode 0600) as the third argument.

## What you get

| Call | Purpose |
|---|---|
| `seal(input, out, force, ...)` | Compress (zstd) then encrypt one file |
| `open(input, out, force, ...)` | Decrypt and decompress; wrong phrase is refused |
| `inspect(path, json)` | Header/KDF/frames without a passphrase |
| `demo()` | Offline proof with numbers for this machine |
| `docs(section)` | Bundled manual, no network |
| `version()` / `licenses()` | Engine banner and full license text |

## Override the engine

```bash
B4N1_ENC_BIN=/opt/b4n1-enc java -cp ... App
```

## License

Business Source License 1.1 (BUSL-1.1). See LICENSE and EULA.txt.
