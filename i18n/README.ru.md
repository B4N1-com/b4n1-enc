<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**Запечатайте один файл с помощью парольной фразы и откройте его где угодно. Один предварительно скомпилированный движок, семь тонких SDK обертки. Ни хранилища, ни демона, ни сети.**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 Полное руководство — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 Установка — 7 языков, 1 движок

| Реестр | Язык | Упаковка | Команда |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Каждый пакет использует **один и тот же движок** (предварительно скомпилированный, компилятор не требуется). SDK — это тонкие оболочки, которые создают движок для вашей платформы. Он загружается с GitHub выпущен при первом использовании и проверен на соответствие `SHA256SUMS`.

Еще не опубликовано: npm (`b4n1-enc`), Packagist (`b4n1/b4n1-enc`) и Maven Центральный (`com.b4n1:b4n1-enc`). Go у модуля еще нет тега версии, поэтому `go get` разрешается до последнего коммита.

---

## 🚀 Быстрый старт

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

Парольная фраза никогда не является аргументом: `/proc/<pid>/cmdline` читается каждым пользователем. Используйте окружающую среду, `B4N1_ENC_PASSPHRASE_FILE` (режим 0600) или подсказку терминала.

---

## 🛡️ Что он делает

- **Одна команда**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Большие файлы тоже**: 10 ГБ никогда не сидят в памяти — кадры по 64 КиБ.
- **Сжать, затем зашифровать**: zstd запускается перед шифрованием, поэтому запечатанный файл становится меньше, а исходный размер не теряется.
- **Честный**: вырезанный или отредактированный файл отклонен; неправильная фраза никогда не разрушает пункт назначения, потому что ничего не пишется до того, как фраза будет доказана.
- **Открытый формат**: формат документирован, и файл можно открыть на другом языке с помощью стандартных библиотек (`docs/manual.md`).

---

## 🖥 Поддержка платформы

| Платформа | Архитектуры |
|----------|---------------|
| **Linux** | x86_64, arm64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | х86_64, х86 |
| **macOS** | x86_64, arm64 |
| **Windows** | х86_64, х86 |

---

## 📚 Документация

- [Руководство](../docs/manual.md) — быстрый старт, формат файла, что делает каждый слой, открытие запечатанного файла с другого языка, а что нет.
- [Примеры](../examples/README.md) — размеренный путь туда и обратно и один файл от руки.

---

## 📄 Лицензия

Лицензия Business Source 1.1 — см. [ЛИЦЕНЗИЯ](../LICENSE) и [EULA.текст](../EULA.txt). Уведомления третьих сторон в [THIRD-PARTY-NOTICES.txt]](../THIRD-PARTY-NOTICES.txt).
