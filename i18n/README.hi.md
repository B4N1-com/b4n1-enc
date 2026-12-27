<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**एक फ़ाइल को पासफ़्रेज़ से सील करें और इसे कहीं भी खोलें। एक पूर्व संकलित इंजन, सात पतले SDK रैपर. कोई वॉल्ट नहीं, कोई डेमॉन नहीं, कोई नेटवर्क नहीं।**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 पूर्ण मैनुअल - [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 इंस्टालेशन - 7 भाषाएँ, 1 इंजन

| रजिस्ट्री | भाषा | पैकेट | आज्ञा |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

प्रत्येक पैकेज **समान इंजन** का उपयोग करता है (पूर्व संकलित, किसी कंपाइलर की आवश्यकता नहीं)। एसडीके पतले रैपर होते हैं जो आपके प्लेटफ़ॉर्म के लिए इंजन तैयार करते हैं। इसे से डाउनलोड किया गया है GitHub पहले उपयोग पर जारी करें और इसके विरुद्ध सत्यापित करें `SHA256SUMS`.

अभी तक प्रकाशित नहीं हुआ: npm (`b4n1-enc`), Packagist (`b4n1/b4n1-enc`) और Maven सेंट्रल (`com.b4n1:b4n1-enc`). Go मॉड्यूल में अभी तक कोई संस्करण टैग नहीं है, इसलिए `go get` नवीनतम प्रतिबद्धता का समाधान करता है।

---

## 🚀 त्वरित शुरुआत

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

पासफ़्रेज़ कभी भी तर्क नहीं है: `/proc/<pid>/cmdline` प्रत्येक उपयोगकर्ता द्वारा पठनीय है। पर्यावरण का उपयोग करें, `B4N1_ENC_PASSPHRASE_FILE` (मोड 0600) या टर्मिनल प्रॉम्प्ट।

---

## 🛡️ यह क्या करता है

- **एक आदेश**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **बड़ी फ़ाइलें भी**: 10 जीबी कभी भी मेमोरी में नहीं बैठती - 64 KiB फ़्रेम।
- **संपीड़ित करें, फिर एन्क्रिप्ट करें**: zstd एन्क्रिप्शन से पहले चलता है, इसलिए सील की गई फ़ाइल छोटी होती है और मूल आकार लीक नहीं होता है।
- **ईमानदार**: कटी हुई या संपादित फ़ाइल अस्वीकार कर दी जाती है; एक गलत मुहावरा कभी भी मंजिल को नष्ट नहीं करता क्योंकि मुहावरा सिद्ध होने से पहले कुछ भी नहीं लिखा जाता।
- **खुला प्रारूप**: प्रारूप प्रलेखित है, और एक फ़ाइल को मानक पुस्तकालयों के साथ किसी अन्य भाषा से खोला जा सकता है (`docs/manual.md`).

---

## 🖥 प्लेटफार्म समर्थन

| प्लैटफ़ॉर्म | वास्तुकला |
|----------|---------------|
| **Linux** | x86_64, आर्म64, x86 |
| **macOS** | x86_64, आर्म64 |
| **Windows** | x86_64, x86 |
| **macOS** | x86_64, आर्म64 |
| **Windows** | x86_64, x86 |

---

## 📚 दस्तावेज़ीकरण

- [नियमावली](../docs/manual.md) - त्वरित शुरुआत, फ़ाइल स्वरूप, प्रत्येक परत क्या करती है, किसी अन्य भाषा से सीलबंद फ़ाइल खोलना, और यह क्या नहीं है।
- [उदाहरण](../examples/README.md) - एक मापी गई राउंड ट्रिप और हाथ से एक फ़ाइल।

---

## 📄लाइसेंस

बिजनेस सोर्स लाइसेंस 1.1 - देखें [लाइसेंस](../LICENSE) और [EULA।TXT](../EULA.txt). [THIRD-PARTY-NOTICES.txt में तृतीय-पक्ष नोटिस](../THIRD-PARTY-NOTICES.txt).
