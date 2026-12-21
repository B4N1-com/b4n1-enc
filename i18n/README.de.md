<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Eine Datei mit einer Passphrase versiegeln und überall öffnen." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**Eine Datei mit einer Passphrase versiegeln und überall öffnen. Eine vorkompilierte Maschine, sieben dünne SDK-Hüllen. Kein Tresor, kein Dienst, kein Netzwerk.**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![npm](https://img.shields.io/npm/v/b4n1-enc.svg)](https://www.npmjs.com/package/b4n1-enc)
[![npm downloads](https://img.shields.io/npm/dm/b4n1-enc.svg)](https://www.npmjs.com/package/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Packagist](https://img.shields.io/packagist/v/b4n1/b4n1-enc.svg)](https://packagist.org/packages/b4n1/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 Vollständiges Handbuch — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 Installation — 7 Sprachen, 1 Maschine

| Registrierung | Sprache | Paket | Befehl |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | Maven-Abhängigkeit hinzufügen |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Alle sieben Pakete nutzen **dieselbe Maschine** (vorkompiliert, kein Compiler nötig). Die SDKs sind dünne Hüllen, die die Maschine für deine Plattform starten. Sie wird beim ersten Aufruf aus dem GitHub-Release geladen und gegen `SHA256SUMS` geprüft.

---

## 🚀 Schnellstart

```bash
export B4N1_ENC_PASSPHRASE='eine lange Phrase, die du nicht vergisst'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

Die Passphrase ist nie ein Argument: `/proc/<pid>/cmdline` kann jeder lesen. Nutze die Umgebung, `B4N1_ENC_PASSPHRASE_FILE` (Modus 0600) oder die Abfrage im Terminal.

---

## 🛡️ Was es tut

- **Ein Befehl**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Auch große Dateien**: 10 GB passen nicht in den Speicher — Rahmen von 64 KiB.
- **Erst komprimieren, dann verschlüsseln**: zstd vor der Verschlüsselung macht die versiegelte Datei kleiner und verrät die Originalgröße nicht.
- **Ehrlich**: eine abgeschnittene oder geänderte Datei wird abgelehnt; eine falsche Phrase zerstört das Ziel nie.
- **Offenes Format**: dokumentiert und mit Standardbibliotheken aus jeder Sprache zu öffnen (`docs/manual.md`).

---

## 🖥 Plattformen

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86).

---

## 📄 Lizenz

Business Source License 1.1 — siehe [LICENSE](../LICENSE) und [EULA.txt](../EULA.txt).
