<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — ひとつのファイルをフレーズで封じ、どこでも開く。" width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**ひとつのファイルをフレーズで封じ、どこでも開く。プリコンパイル済みエンジン1つ、薄いSDKラッパー7つ。保管庫もサービスもネットワークも不要。**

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

> **📖 完全マニュアル — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 インストール — 7言語、1エンジン

| レジストリ | 言語 | パッケージ | コマンド |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | Maven 依存を追加 |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

7つのパッケージはすべて**同じエンジン**を使います（プリコンパイル済み、コンパイラ不要）。SDK は薄いラッパーで、お使いのプラットフォームのエンジンを起動します。初回利用時に GitHub リリースからダウンロードし、`SHA256SUMS` で検証します。

---

## 🚀 クイックスタート

```bash
export B4N1_ENC_PASSPHRASE='忘れない長いフレーズ'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

フレーズは決して引数になりません: `/proc/<pid>/cmdline` は誰でも読めます。環境変数、`B4N1_ENC_PASSPHRASE_FILE`（モード 0600）、またはターミナルでの入力を使ってください。

---

## 🛡️ できること

- **1コマンド**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`。
- **大きいファイルも**: 10 GB をメモリに載せない — 64 KiB のフレーム。
- **圧縮してから暗号化**: zstd を暗号化前に実行するので、封じたファイルは小さくなり、元のサイズも漏れません。
- **正直**: 切れたり改変されたファイルは拒否。間違ったフレーズでも書き込み先を壊しません。
- **開かれた形式**: 文書化され、標準ライブラリで他言語から開けます（`docs/manual.md`）。

---

## 🖥 プラットフォーム

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86)。

---

## 📄 ライセンス

Business Source License 1.1 — [LICENSE](../LICENSE) と [EULA.txt](../EULA.txt) を参照。
