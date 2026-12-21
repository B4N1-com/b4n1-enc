<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Запечатайте файл парольной фразой и откройте его где угодно." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**Запечатайте файл парольной фразой и откройте его где угодно. Один заранее собранный движок, семь тонких оболочек SDK. Без хранилища, без службы, без сети.**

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

> **📖 Полное руководство — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 Установка — 7 языков, 1 движок

| Реестр | Язык | Пакет | Команда |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | добавьте зависимость Maven |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Все семь пакетов используют **один и тот же движок** (заранее собран, компилятор не нужен). SDK — тонкие оболочки, которые запускают движок для вашей платформы. Он скачивается из релиза GitHub при первом запуске и проверяется по `SHA256SUMS`.

---

## 🚀 Быстрый старт

```bash
export B4N1_ENC_PASSPHRASE='длинная фраза, которую вы не забудете'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

Фраза никогда не передаётся аргументом: `/proc/<pid>/cmdline` может прочитать любой. Используйте переменную среды, `B4N1_ENC_PASSPHRASE_FILE` (режим 0600) или запрос в терминале.

---

## 🛡️ Что он делает

- **Одна команда**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Большие тоже**: 10 ГБ не помещаются в памяти — кадры по 64 КиБ.
- **Сначала сжатие, потом шифрование**: zstd до шифрования, поэтому запечатанный файл меньше, а исходный размер не раскрывается.
- **Честно**: обрезанный или изменённый файл отклоняется; неверная фраза никогда не портит цель.
- **Открытый формат**: описан и открывается из любого языка стандартными библиотеками (`docs/manual.md`).

---

## 🖥 Платформы

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86).

---

## 📄 Лицензия

Business Source License 1.1 — см. [LICENSE](../LICENSE) и [EULA.txt](../EULA.txt).
