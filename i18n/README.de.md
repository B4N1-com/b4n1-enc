<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**Versiegeln Sie eine Datei mit einer Passphrase und öffnen Sie sie an einem beliebigen Ort. Eine vorkompilierte Engine, sieben Thin SDK Wrapper. Kein Tresor, kein Daemon, kein Netzwerk.**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 Vollständiges Handbuch – [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 Installation – 7 Sprachen, 1 Engine

| Registrierung | Sprache | Paket | Befehl |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Jedes Paket verwendet die **gleiche Engine** (vorkompiliert, kein Compiler erforderlich). Die SDKs sind dünne Wrapper, die die Engine für Ihre Plattform erzeugen. Es wird von heruntergeladen GitHub Freigabe bei der ersten Verwendung und überprüft gegen seine `SHA256SUMS`.

Noch nicht veröffentlicht: npm (`b4n1-enc`), Packagist (`b4n1/b4n1-enc`) Und Maven Zentral (`com.b4n1:b4n1-enc`). Der Go Modul hat noch kein Versions-Tag, also `go get` wird zum neuesten Commit aufgelöst.

---

## 🚀 Schnellstart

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

Die Passphrase ist niemals ein Argument: `/proc/<pid>/cmdline` ist für jeden Benutzer lesbar. Nutzen Sie die Umgebung, `B4N1_ENC_PASSPHRASE_FILE` (Modus 0600) oder die Terminal-Eingabeaufforderung.

---

## 🛡️ Was es bewirkt

- **Ein Befehl**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Auch große Dateien**: 10 GB verbleiben nie im Speicher – 64-KiB-Frames.
- **Komprimieren, dann verschlüsseln**: zstd wird vor der Verschlüsselung ausgeführt, sodass die versiegelte Datei kleiner ist und die Originalgröße nicht verloren geht.
- **Ehrlich**: Eine ausgeschnittene oder bearbeitete Datei wird abgelehnt; Ein falscher Satz zerstört niemals das Ziel, da nichts geschrieben wird, bevor der Satz bewiesen ist.
- **Format öffnen**: Das Format ist dokumentiert und eine Datei kann aus einer anderen Sprache mit Standardbibliotheken geöffnet werden (`docs/manual.md`).

---

## 🖥 Plattformunterstützung

| Plattform | Architekturen |
|----------|---------------|
| **Linux** | x86_64, arm64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | x86_64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | x86_64, x86 |

---

## 📚 Dokumentation

- [Handbuch](../docs/manual.md) – Schnellstart, das Dateiformat, was jede Ebene tut, Öffnen einer versiegelten Datei aus einer anderen Sprache und was nicht.
- [Beispiele](../examples/README.md) — eine gemessene Hin- und Rückfahrt und eine Datei von Hand.

---

## 📄 Lizenz

Business Source-Lizenz 1.1 – siehe [LIZENZ](../LICENSE) Und [EULA.txt](../EULA.txt). Hinweise Dritter in [THIRD-PARTY-NOTICES.txt](../THIRD-PARTY-NOTICES.txt).
