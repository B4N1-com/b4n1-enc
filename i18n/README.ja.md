<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

** 1 つのファイルをパスフレーズで保護し、どこでも開くことができます。 1 つのプリコンパイル済みエンジン、7 つのシン SDK ラッパー。ボールトもデーモンもネットワークもありません。**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 完全なマニュアル — [docs/manual.md]](../docs/manual.md)**

</div>

---

## 📦 インストール — 7 言語、1 エンジン

| レジストリ | 言語 | パッケージ | 指示 |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

すべてのパッケージは **同じエンジン** を使用します (プリコンパイル済み、コンパイラーは必要ありません)。 SDK は、プラットフォームのエンジンを生成する薄いラッパーです。からダウンロードされます。 GitHub 最初の使用時にリリースされ、その `SHA256SUMS`。

まだ公開されていません: npm (`b4n1-enc`）、 Packagist (`b4n1/b4n1-enc`） そして Maven 中央 (`com.b4n1:b4n1-enc`）。の Go モジュールにはまだバージョンタグがないため、 `go get` 最新のコミットに解決されます。

---

## 🚀 クイックスタート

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

パスフレーズは引数ではありません。 `/proc/<pid>/cmdline` すべてのユーザーが読むことができます。環境を利用して、 `B4N1_ENC_PASSPHRASE_FILE` (モード 0600) またはターミナル プロンプト。

---

## 🛡️ 何をするのか

- **1 つのコマンド**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`。
- **大きなファイルも**: 10 GB がメモリに収まることはありません - 64 KiB フレーム。
- **圧縮してから暗号化**: zstd は暗号化の前に実行されるため、封印されたファイルは小さくなり、元のサイズは漏洩されません。
- **正直**: 切り取りまたは編集されたファイルは拒否されます。フレーズが証明されるまでは何も書かれないため、間違ったフレーズによって宛先が破壊されることはありません。
- **オープン形式**: 形式は文書化されており、標準ライブラリを使用して別の言語からファイルを開くことができます (`docs/manual.md`）。

---

## 🖥 プラットフォームのサポート

| プラットフォーム | アーキテクチャ |
|----------|---------------|
| **Linux** | x86_64、arm64、x86 |
| **macOS** | x86_64、arm64 |
| **Windows** | x86_64、x86 |
| **macOS** | x86_64、arm64 |
| **Windows** | x86_64、x86 |

---

## 📚 ドキュメント

- [マニュアル]](../docs/manual.md) — クイック スタート、ファイル形式、各レイヤーの機能、別の言語からシールされたファイルを開くこと、およびそうでないもの。
- [例](../examples/README.md) — 往復を測定し、手作業でファイルを 1 つ作成します。

---

## 📄ライセンス

ビジネス ソース ライセンス 1.1 — [ライセンス] を参照](../LICENSE) そして [EULA。TXT](../EULA.txt)。 [THIRD-PARTY-NOTICES.txt] のサードパーティ通知](../THIRD-PARTY-NOTICES.txt)。
