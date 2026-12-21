# Examples — b4n1-enc

Seal one file with a passphrase and open it anywhere. Every example runs
offline against the engine on this machine.

## 1. Measured round trip, no setup

```bash
b4n1-enc demo
```

It prints real numbers for this machine: KDF cost, compression ratio, frames
and the seal/open round trip.

## 2. One file by hand

```bash
printf 'linea uno\n' > carta.txt
B4N1_ENC_PASSPHRASE='a long phrase you will not forget' b4n1-enc seal carta.txt
B4N1_ENC_PASSPHRASE='a long phrase you will not forget' b4n1-enc open carta.txt.b4n1enc vuelta.txt
b4n1-enc inspect carta.txt.b4n1enc --json
```

The passphrase travels through the environment: never in `argv`, where
`/proc/<pid>/cmdline` would expose it. `inspect` needs no passphrase.

## 3. From a wrapper (Python)

```python
from b4n1enc import EncClient

client = EncClient(passphrase="a long phrase you will not forget")
client.seal("carta.txt")            # -> carta.txt.b4n1enc
client.open("carta.txt.b4n1enc")    # -> carta.txt
```

The other six wrappers do the same call: `sdks/node`, `sdks/ruby`, `sdks/php`,
`sdks/go`, `sdks/java`, `sdks/csharp`.

## 4. Manual, offline, from the binary

```bash
b4n1-enc docs --list
b4n1-enc docs --section quickstart
```
