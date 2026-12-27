<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**Selle un archivo con una frase de contraseña y ábralo en cualquier lugar. Un motor precompilado, siete delgados SDK envoltorios. Sin bóveda, sin demonio, sin red.**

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

## 📦 Instalación: 7 idiomas, 1 motor

| Registro | Idioma | Paquete | Dominio |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Cada paquete utiliza el **mismo motor** (precompilado, no se necesita compilador). Los SDK son envoltorios finos que generan el motor de su plataforma. Se descarga del GitHub lanzamiento en el primer uso y verificado contra su `SHA256SUMS`.

Aún no publicado: npm (`b4n1-enc`), Packagist (`b4n1/b4n1-enc`) y Maven Centro (`com.b4n1:b4n1-enc`). El Go El módulo aún no tiene etiqueta de versión, por lo que `go get` se resuelve en la última confirmación.

---

## 🚀 Inicio rápido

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

La frase de contraseña nunca es un argumento: `/proc/<pid>/cmdline` es legible por todos los usuarios. Utilice el medio ambiente, `B4N1_ENC_PASSPHRASE_FILE` (modo 0600) o el indicador del terminal.

---

## 🛡️ Qué hace

- **Un comando**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **También archivos grandes**: 10 GB nunca se quedan en la memoria: fotogramas de 64 KiB.
- **Comprimir, luego cifrar**: zstd se ejecuta antes del cifrado, por lo que el archivo sellado es más pequeño y no se filtra el tamaño original.
- **Honesto**: se rechaza un archivo cortado o editado; una frase equivocada nunca destruye el destino porque no se escribe nada antes de que se pruebe la frase.
- **Formato abierto**: el formato está documentado y un archivo se puede abrir desde otro idioma con bibliotecas estándar (`docs/manual.md`).

---

## 🖥 Soporte de plataforma

| Plataforma | Arquitecturas |
|----------|---------------|
| **Linux** | x86_64, arm64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | x86_64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | x86_64, x86 |

---

## 📚 Documentación

- [Manual](../docs/manual.md) — inicio rápido, el formato del archivo, qué hace cada capa, abrir un archivo sellado desde otro idioma y qué no.
- [Ejemplos](../examples/README.md) — un viaje de ida y vuelta medido y una lima a mano.

---

## 📄 Licencia

Licencia de origen empresarial 1.1: consulte [LICENCIA](../LICENSE) y [EULA.TXT](../EULA.txt). Avisos de terceros en [NOTICIAS-TERCEROS.txt](../THIRD-PARTY-NOTICES.txt).
