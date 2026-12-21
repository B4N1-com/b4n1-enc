<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — एक फ़ाइल को वाक्यांश से सील करें और उसे कहीं भी खोलें।" width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**एक फ़ाइल को वाक्यांश से सील करें और उसे कहीं भी खोलें। एक पहले से बना इंजन, सात पतले SDK रैपर। न तिजोरी, न सेवा, न नेटवर्क।**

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

> **📖 पूरा मैनुअल — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 इंस्टॉल — 7 भाषाएँ, 1 इंजन

| रजिस्ट्री | भाषा | पैकेज | कमांड |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | Maven निर्भरता जोड़ें |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

सातों पैकेज **एक ही इंजन** का उपयोग करते हैं (पहले से बना, कंपाइलर की ज़रूरत नहीं)। SDK पतले रैपर हैं जो आपके प्लेटफ़ॉर्म का इंजन चलाते हैं। पहले उपयोग पर इसे GitHub रिलीज़ से डाउनलोड करके `SHA256SUMS` से जाँचा जाता है।

---

## 🚀 तेज़ शुरुआत

```bash
export B4N1_ENC_PASSPHRASE='एक लंबा वाक्यांश जो आप नहीं भूलेंगे'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

वाक्यांश कभी तर्क नहीं होता: `/proc/<pid>/cmdline` हर उपयोगकर्ता पढ़ सकता है। पर्यावरण, `B4N1_ENC_PASSPHRASE_FILE` (मोड 0600) या टर्मिनल प्रश्न का उपयोग करें।

---

## 🛡️ यह क्या करता है

- **एक कमांड**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **बड़ी फ़ाइलें भी**: 10 GB मेमोरी में नहीं आते — 64 KiB के फ़्रेम।
- **पहले दबाएँ, फिर एन्क्रिप्ट करें**: zstd एन्क्रिप्शन से पहले, इसलिए सील फ़ाइल छोटी होती है और मूल आकार उजागर नहीं होता।
- **ईमानदार**: कटी या बदली फ़ाइल अस्वीकार होती है; गलत वाक्यांश गंतव्य को कभी नष्ट नहीं करता।
- **खुला फ़ॉर्मेट**: प्रलेखित, और किसी भी भाषा से मानक लाइब्रेरी से खुलता है (`docs/manual.md`).

---

## 🖥 प्लेटफ़ॉर्म

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86).

---

## 📄 लाइसेंस

Business Source License 1.1 — देखें [LICENSE](../LICENSE) और [EULA.txt](../EULA.txt).
