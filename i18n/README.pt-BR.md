<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

** Sele um arquivo com uma senha e abra-o em qualquer lugar. Um mecanismo pré-compilado, sete thin SDK invólucros. Sem cofre, sem daemon, sem rede.**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 Manual completo — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 Instalação — 7 idiomas, 1 mecanismo

| Registro | Linguagem | Pacote | Comando |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Cada pacote usa o **mesmo mecanismo** (pré-compilado, sem necessidade de compilador). Os SDKs são wrappers finos que geram o mecanismo para sua plataforma. Ele é baixado do GitHub liberação no primeiro uso e verificado em relação ao seu `SHA256SUMS`.

Ainda não publicado: npm (`b4n1-enc`), Packagist (`b4n1/b4n1-enc`) e Maven Central (`com.b4n1:b4n1-enc`). O Go módulo ainda não tem tag de versão, então `go get` resolve para o commit mais recente.

---

## 🚀 Início rápido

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

A senha nunca é um argumento: `/proc/<pid>/cmdline` é legível por todos os usuários. Use o meio ambiente, `B4N1_ENC_PASSPHRASE_FILE` (modo 0600) ou o prompt do terminal.

---

## 🛡️ O que faz

- **Um comando**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Arquivos grandes também**: 10 GB nunca ficam na memória – quadros de 64 KiB.
- **Comprimir e depois criptografar**: o zstd é executado antes da criptografia, portanto o arquivo selado é menor e o tamanho original não vaza.
- **Honesto**: um arquivo cortado ou editado é rejeitado; uma frase errada nunca destrói o destino porque nada é escrito antes que a frase seja comprovada.
- **Formato aberto**: o formato é documentado e um arquivo pode ser aberto de outro idioma com bibliotecas padrão (`docs/manual.md`).

---

## 🖥 Suporte de plataforma

| Plataforma | Arquiteturas |
|----------|---------------|
| **Linux** | x86_64, arm64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | x86_64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | x86_64, x86 |

---

## 📚 Documentação

- [Manual](../docs/manual.md) — início rápido, o formato do arquivo, o que cada camada faz, abrir um arquivo lacrado de outro idioma e o que não é.
- [Exemplos](../examples/README.md) — uma viagem de ida e volta medida e um arquivo à mão.

---

## 📄 Licença

Licença de fonte comercial 1.1 — consulte [LICENÇA](../LICENSE) e [EULA.TXT](../EULA.txt). Avisos de terceiros em [THIRD-PARTY-NOTICES.txt](../THIRD-PARTY-NOTICES.txt).
