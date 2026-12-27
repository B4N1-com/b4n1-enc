<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**أغلق ملفًا واحدًا باستخدام عبارة مرور وافتحه في أي مكان. محرك واحد مُجمَّع مسبقًا، سبعة محركات رفيعة SDK مغلفة. لا يوجد قبو ولا برنامج خفي ولا شبكة.**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 الدليل الكامل — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 التثبيت — 7 لغات، محرك واحد

| التسجيل | لغة | طَرد | يأمر |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

تستخدم كل حزمة **نفس المحرك** (مترجم مسبقًا، لا حاجة إلى مترجم). إن مجموعات SDK عبارة عن أغلفة رفيعة تعمل على إنتاج المحرك لنظامك الأساسي. يتم تنزيله من GitHub الإصدار عند الاستخدام الأول والتحقق منه `SHA256SUMS`.

لم تنشر بعد: npm (`b4n1-enc`)، Packagist (`b4n1/b4n1-enc`) و Maven المركزية (`com.b4n1:b4n1-enc`). ال Go الوحدة لا تحتوي على علامة إصدار حتى الآن، لذلك `go get` يقرر الالتزام الأخير.

---

## 🚀 بداية سريعة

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

عبارة المرور ليست وسيطة أبدًا: `/proc/<pid>/cmdline` يمكن قراءتها من قبل كل مستخدم. استخدام البيئة، `B4N1_ENC_PASSPHRASE_FILE` (الوضع 0600) أو المطالبة الطرفية.

---

## 🛡️ ماذا يفعل

- **أمر واحد**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **الملفات الكبيرة أيضًا**: 10 جيجابايت لا تبقى في الذاكرة أبدًا - 64 كيلو بايت من الإطارات.
- **الضغط ثم التشفير**: يتم تشغيل zstd قبل التشفير، وبالتالي يكون الملف المختوم أصغر حجمًا ولا يتم تسريب الحجم الأصلي.
- **صادق**: يتم رفض الملف المقطوع أو المحرر؛ العبارة الخاطئة لا تدمر الوجهة أبدًا لأنه لا يتم كتابة أي شيء قبل إثبات العبارة.
- **تنسيق مفتوح**: يتم توثيق التنسيق، ويمكن فتح ملف من لغة أخرى باستخدام المكتبات القياسية (`docs/manual.md`).

---

## 🖥 دعم المنصة

| منصة | أبنية |
|----------|---------------|
| **Linux** | x86_64, الذراع64, x86 |
| **macOS** | x86_64, الذراع64 |
| **Windows** | x86_64, x86 |
| **macOS** | x86_64, الذراع64 |
| **Windows** | x86_64, x86 |

---

## 📚 التوثيق

- [يدوي](../docs/manual.md) — البداية السريعة، وتنسيق الملف، وما تفعله كل طبقة، وفتح ملف مغلق من لغة أخرى، وما هو ليس كذلك.
- [أمثلة](../examples/README.md) - رحلة ذهابًا وإيابًا مقاسة وملفًا واحدًا يدويًا.

---

## 📄 الترخيص

ترخيص مصدر الأعمال 1.1 - راجع [الترخيص](../LICENSE) و [EULA.رسالة قصيرة](../EULA.txt). إشعارات الطرف الثالث في [THIRD-PARTY-NOTICES.txt](../THIRD-PARTY-NOTICES.txt).
