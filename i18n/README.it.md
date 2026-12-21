<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Sigilla un file con una frase e aprilo ovunque." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**Sigilla un file con una frase e aprilo ovunque. Un motore precompilato, sette sottili involucri SDK. Nessuna cassaforte, nessun servizio, nessuna rete.**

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

> **📖 Manuale completo — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 Installazione — 7 linguaggi, 1 motore

| Registro | Linguaggio | Pacchetto | Comando |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | aggiungi la dipendenza Maven |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Tutti e sette i pacchetti usano lo **stesso motore** (precompilato, nessun compilatore richiesto). Gli SDK sono sottili involucri che avviano il motore della tua piattaforma. Viene scaricato dalla release GitHub al primo uso e verificato con `SHA256SUMS`.

---

## 🚀 Avvio rapido

```bash
export B4N1_ENC_PASSPHRASE='una frase lunga che non dimenticherai'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

La frase non è mai un argomento: `/proc/<pid>/cmdline` è leggibile da tutti. Usa l'ambiente, `B4N1_ENC_PASSPHRASE_FILE` (modo 0600) o la domanda nel terminale.

---

## 🛡️ Cosa fa

- **Un comando**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Grandi anche**: 10 GB non stanno in memoria — frame da 64 KiB.
- **Comprimi, poi cifra**: zstd prima della cifratura, così il file sigillato è più piccolo e la dimensione originale non trapela.
- **Onesto**: un file tagliato o modificato viene rifiutato; una frase sbagliata non distrugge mai la destinazione.
- **Formato aperto**: documentato e apribile da un altro linguaggio con librerie standard (`docs/manual.md`).

---

## 🖥 Piattaforme

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86).

---

## 📄 Licenza

Business Source License 1.1 — vedi [LICENSE](../LICENSE) e [EULA.txt](../EULA.txt).
