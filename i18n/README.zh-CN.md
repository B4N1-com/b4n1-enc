<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — 用一句话封存一个文件，随处打开。" width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**用一句话封存一个文件，随处打开。一个预编译引擎，七个轻量 SDK 封装。无保险库、无服务、无网络。**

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

> **📖 完整手册 — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 安装 — 7 种语言，1 个引擎

| 仓库 | 语言 | 包 | 命令 |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | 添加 Maven 依赖 |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

七个包使用**同一个引擎**（预编译，无需编译器）。SDK 是轻量封装，启动你所在平台的引擎。首次使用时从 GitHub 发布页下载，并用 `SHA256SUMS` 校验。

---

## 🚀 快速开始

```bash
export B4N1_ENC_PASSPHRASE='一句你不会忘记的长话'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

口令永远不会作为参数传递：`/proc/<pid>/cmdline` 任何人都能读。请使用环境变量、`B4N1_ENC_PASSPHRASE_FILE`（权限 0600）或终端提示。

---

## 🛡️ 它做什么

- **一条命令**：`b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`。
- **大文件也行**：10 GB 不会放进内存 — 64 KiB 帧。
- **先压缩再加密**：加密前运行 zstd，封存文件更小，也不暴露原始大小。
- **诚实**：被截断或修改的文件会被拒绝；错误口令绝不会破坏目标。
- **开放格式**：有文档，可用标准库从其他语言打开（`docs/manual.md`）。

---

## 🖥 平台

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86)。

---

## 📄 许可证

Business Source License 1.1 — 见 [LICENSE](../LICENSE) 和 [EULA.txt](../EULA.txt)。
