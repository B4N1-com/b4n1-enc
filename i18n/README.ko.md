<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — 파일 하나를 구문으로 봉인하고 어디서든 열기." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**파일 하나를 구문으로 봉인하고 어디서든 여십시오. 미리 빌드된 엔진 하나, 얇은 SDK 래퍼 일곱 개. 보관소도, 서비스도, 네트워크도 없습니다.**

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

> **📖 전체 매뉴얼 — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 설치 — 7개 언어, 1개 엔진

| 레지스트리 | 언어 | 패키지 | 명령 |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | Maven 의존성 추가 |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

일곱 패키지 모두 **같은 엔진**을 씁니다(미리 빌드됨, 컴파일러 불필요). SDK는 사용자의 플랫폼용 엔진을 실행하는 얇은 래퍼입니다. 처음 사용할 때 GitHub 릴리스에서 내려받고 `SHA256SUMS`로 검증합니다.

---

## 🚀 빠른 시작

```bash
export B4N1_ENC_PASSPHRASE='잊지 않을 긴 문구'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

구문은 절대 인자가 아닙니다: `/proc/<pid>/cmdline`은 누구나 읽을 수 있습니다. 환경 변수, `B4N1_ENC_PASSPHRASE_FILE`(모드 0600), 또는 터미널 입력을 사용하세요.

---

## 🛡️ 기능

- **명령 하나**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **큰 파일도**: 10 GB를 메모리에 올리지 않습니다 — 64 KiB 프레임.
- **압축 후 암호화**: 암호화 전에 zstd를 돌려 봉인 파일이 작아지고 원본 크기가 드러나지 않습니다.
- **정직함**: 잘렸거나 변조된 파일은 거부됩니다. 틀린 구문은 대상을 절대 망가뜨리지 않습니다.
- **열린 형식**: 문서화되어 있고 표준 라이브러리로 다른 언어에서 열 수 있습니다(`docs/manual.md`).

---

## 🖥 플랫폼

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86).

---

## 📄 라이선스

Business Source License 1.1 — [LICENSE](../LICENSE)와 [EULA.txt](../EULA.txt) 참조.
