<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Sella un fichero con una frase y ábrelo en cualquier máquina." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**Sella un fichero con una frase y ábrelo en cualquier máquina. Un motor precompilado, siete envoltorios SDK finos. Sin bóveda, sin demonio, sin red.**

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

> **📖 Manual completo — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 Instalación — 7 lenguajes, 1 motor

| Registro | Lenguaje | Paquete | Comando |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | añade la dependencia Maven |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Los siete paquetes usan el **mismo motor** (precompilado, no hace falta compilador). Los SDK son envoltorios finos que ejecutan el motor de tu plataforma. Se descarga del release de GitHub la primera vez y se verifica contra su `SHA256SUMS`.

---

## 🚀 Inicio rápido

```bash
export B4N1_ENC_PASSPHRASE='una frase larga que no olvidarás'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

La frase nunca es un argumento: `/proc/<pid>/cmdline` lo puede leer cualquiera. Usa el entorno, `B4N1_ENC_PASSPHRASE_FILE` (modo 0600) o la pregunta en la terminal.

---

## 🛡️ Qué hace

- **Un comando**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Grande también**: 10 GB no caben en memoria — tramas de 64 KiB.
- **Comprime y luego cifra**: zstd antes de cifrar, así el fichero sellado es más pequeño y no se filtra el tamaño original.
- **No miente**: un fichero cortado o editado se rechaza; una frase mala no destruye el destino.
- **Formato abierto**: está documentado y se puede abrir desde otro lenguaje con bibliotecas estándar (`docs/manual.md`).

---

## 🖥 Plataformas

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86).

---

## 📄 Licencia

Business Source License 1.1 — consulta [LICENSE](../LICENSE) y [EULA.txt](../EULA.txt).
