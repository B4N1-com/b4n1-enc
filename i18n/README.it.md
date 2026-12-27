<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**Sigillare un file con una passphrase e aprirlo ovunque. Un motore precompilato, sette sottili SDK involucri. Nessun vault, nessun demone, nessuna rete.**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 Manuale completo — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 Installazione: 7 lingue, 1 motore

| Registro | Lingua | Pacchetto | Comando |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Ogni pacchetto utilizza lo **stesso motore** (precompilato, non è necessario alcun compilatore). Gli SDK sono wrapper sottili che generano il motore per la tua piattaforma. Viene scaricato da GitHub rilasciato al primo utilizzo e verificato rispetto al suo `SHA256SUMS`.

Non ancora pubblicato: npm (`b4n1-enc`), Packagist (`b4n1/b4n1-enc`) E Maven Centrale (`com.b4n1:b4n1-enc`). IL Go module non ha ancora il tag di versione, quindi `go get` si risolve nell'ultimo commit.

---

## 🚀Avvio rapido

```bash
export B4N1_ENC_PASSPHRASE='a long phrase you will not forget'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

```python
# Python
from b4n1enc import EncClient

client = EncClient(passphrase="a long phrase you will not forget")
client.seal("informe.pdf")            # -> informe.pdf.b4n1enc
client.open("informe.pdf.b4n1enc")    # -> informe.pdf
```

```javascript
// Node.js
const { EncClient } = require('b4n1-enc');
const client = new EncClient({ passphrase: 'a long phrase you will not forget' });
client.seal('informe.pdf');
```

La passphrase non è mai un argomento: `/proc/<pid>/cmdline` è leggibile da ogni utente. Usa l'ambiente, `B4N1_ENC_PASSPHRASE_FILE` (modalità 0600) o il prompt del terminale.

---

## 🛡️ Cosa fa

- **Un comando**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Anche file di grandi dimensioni**: 10 GB non rimangono mai in memoria: frame da 64 KiB.
- **Comprimi, quindi crittografa**: zstd viene eseguito prima della crittografia, quindi il file sigillato è più piccolo e la dimensione originale non viene divulgata.
- **Onesto**: un file tagliato o modificato viene rifiutato; una frase sbagliata non distrugge mai la destinazione perché nulla viene scritto prima che la frase sia provata.
- **Formato aperto**: il formato è documentato e un file può essere aperto da un'altra lingua con librerie standard (`docs/manual.md`).

---

## 🖥 Supporto piattaforma

| Piattaforma | Architetture |
|----------|---------------|
| **Linux** | x86_64, arm64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | x86_64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | x86_64, x86 |

---

## 📚 Documentazione

- [Manuale](../docs/manual.md) - avvio rapido, formato del file, cosa fa ogni livello, apertura di un file sigillato da un'altra lingua e cosa non è.
- [Esempi](../examples/README.md) — un viaggio di andata e ritorno misurato e una limatura a mano.

---

## 📄 Licenza

Licenza Business Source 1.1: vedere [LICENZA](../LICENSE) E [EULA.TXT](../EULA.txt). Avvisi di terze parti in [THIRD-PARTY-NOTICES.txt](../THIRD-PARTY-NOTICES.txt).
