<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Sele um arquivo com uma frase e abra-o em qualquer lugar." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**Sele um arquivo com uma frase e abra-o em qualquer lugar. Um motor pré-compilado, sete invólucros SDK finos. Sem cofre, sem serviço, sem rede.**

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

## 📦 Instalação — 7 linguagens, 1 motor

| Registro | Linguagem | Pacote | Comando |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | adicione a dependência Maven |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Os sete pacotes usam o **mesmo motor** (pré-compilado, sem compilador). Os SDKs são invólucros finos que executam o motor da sua plataforma. Ele é baixado do release do GitHub no primeiro uso e verificado contra `SHA256SUMS`.

---

## 🚀 Início rápido

```bash
export B4N1_ENC_PASSPHRASE='uma frase longa que você não vai esquecer'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

A frase nunca é um argumento: `/proc/<pid>/cmdline` é legível por todos. Use o ambiente, `B4N1_ENC_PASSPHRASE_FILE` (modo 0600) ou a pergunta no terminal.

---

## 🛡️ O que faz

- **Um comando**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Grandes também**: 10 GB não cabem na memória — quadros de 64 KiB.
- **Comprima, depois cifra**: zstd antes da cifragem, assim o arquivo selado fica menor e o tamanho original não vaza.
- **Honesto**: um arquivo cortado ou editado é rejeitado; uma frase errada nunca destrói o destino.
- **Formato aberto**: documentado e abrível de outra linguagem com bibliotecas padrão (`docs/manual.md`).

---

## 🖥 Plataformas

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86).

---

## 📄 Licença

Business Source License 1.1 — veja [LICENSE](../LICENSE) e [EULA.txt](../EULA.txt).
