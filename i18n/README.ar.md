<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — اختم ملفًا بعبارة سرية وافتحه في أي مكان." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**اختم ملفًا بعبارة سرية وافتحه في أي مكان. محرك مُجمَّع مسبقًا واحد، وسبعة أغلفة SDK رقيقة. بلا خزنة، بلا خدمة، بلا شبكة.**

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

> **📖 الدليل الكامل — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 التثبيت — 7 لغات، محرك واحد

| السجل | اللغة | الحزمة | الأمر |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | أضف تبعية Maven |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

تستخدم الحزم السبع **المحرك نفسه** (مُجمَّع مسبقًا، بلا حاجة إلى مُجمِّع). SDK أغلفة رقيقة تشغّل المحرك الخاص بمنصتك. يُنزَّل من إصدار GitHub عند أول استخدام ويُتحقق منه عبر `SHA256SUMS`.

---

## 🚀 بداية سريعة

```bash
export B4N1_ENC_PASSPHRASE='عبارة طويلة لن تنساها'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

العبارة ليست معاملًا أبدًا: `/proc/<pid>/cmdline` يمكن لأي مستخدم قراءته. استخدم البيئة أو `B4N1_ENC_PASSPHRASE_FILE` (الوضع 0600) أو السؤال في الطرفية.

---

## 🛡️ ماذا يفعل

- **أمر واحد**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **الكبيرة أيضًا**: 10 غيغابايت لا تتسع في الذاكرة — إطارات بحجم 64 كيبيبايت.
- **اضغط ثم شفّر**: zstd قبل التشفير، فالملف المختوم أصغر ولا يُكشف الحجم الأصلي.
- **صادق**: الملف المقطوع أو المعدَّل يُرفض؛ العبارة الخاطئة لا تُتلف الهدف أبدًا.
- **صيغة مفتوحة**: موثقة ويمكن فتحها من أي لغة بمكتبات قياسية (`docs/manual.md`).

---

## 🖥 المنصات

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86).

---

## 📄 الترخيص

Business Source License 1.1 — انظر [LICENSE](../LICENSE) و[EULA.txt](../EULA.txt).
