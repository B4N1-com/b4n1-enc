<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**使用密码密封一个文件并在任何地方打开它。一个预编译引擎，七个精简引擎 SDK 包装纸。没有保险库，没有守护程序，没有网络。**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 完整手册 — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 安装 — 7 种语言，1 个引擎

| 登记处 | 语言 | 包裹 | 命令 |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

每个包都使用**相同的引擎**（预编译，无需编译器）。 SDK 是薄包装，为您的平台生成引擎。它是从下载的 GitHub 首次使用时发布并根据其进行验证 `SHA256SUMS`。

尚未发布： npm （`b4n1-enc`), Packagist （`b4n1/b4n1-enc`） 和 Maven 中环（`com.b4n1:b4n1-enc`）。这 Go 模块还没有版本标签，所以 `go get` 解析为最新的提交。

---

## 🚀 快速入门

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

密码短语永远不是一个参数： `/proc/<pid>/cmdline` 每个用户都可读。使用环境， `B4N1_ENC_PASSPHRASE_FILE` （模式0600）或终端提示符。

---

## 🛡️ 它有什么作用

- **一个命令**： `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`。
- **大文件也**：10 GB 永远不会驻留在内存中 - 64 KiB 帧。
- **压缩，然后加密**：zstd 在加密之前运行，因此密封的文件更小并且原始大小不会泄漏。
- **诚实**：拒绝剪切或编辑的文件；错误的短语永远不会破坏目的地，因为在证明该短语之前没有任何内容。
- **打开格式**：格式已记录，并且可以使用标准库从另一种语言打开文件（`docs/manual.md`）。

---

## 🖥 平台支持

| 平台 | 架构 |
|----------|---------------|
| **Linux** | x86_64、arm64、x86 |
| **macOS** | x86_64、arm64 |
| **Windows** | x86_64, x86 |
| **macOS** | x86_64、arm64 |
| **Windows** | x86_64, x86 |

---

## 📚 文档

- [手动的](../docs/manual.md) — 快速入门、文件格式、每一层的作用、从另一种语言打开密封文件以及它不是什么。
- [例子](../examples/README.md) — 一次测量的往返行程和一份手工锉刀。

---

## 📄 许可证

商业源许可证 1.1 — 请参阅 [许可证](../LICENSE) 和 [EULA。TXT](../EULA.txt)。 [THIRD-PARTY-NOTICES.txt 中的第三方通知](../THIRD-PARTY-NOTICES.txt)。
