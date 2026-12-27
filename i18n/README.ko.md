<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**암호로 하나의 파일을 봉인하고 어디에서나 열 수 있습니다. 사전 컴파일된 엔진 1개, 씬 엔진 7개 SDK 래퍼. 볼트(Vault), 데몬, 네트워크가 없습니다.**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 전체 매뉴얼 — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 설치 — 7개 언어, 1개 엔진

| 기재 | 언어 | 패키지 | 명령 |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

모든 패키지는 **동일한 엔진**(미리 컴파일되어 있으며 컴파일러가 필요하지 않음)을 사용합니다. SDK는 플랫폼용 엔진을 생성하는 씬 래퍼입니다. 에서 다운로드됩니다. GitHub 처음 사용할 때 릴리스되고 그에 대해 검증되었습니다. `SHA256SUMS`.

아직 게시되지 않음: npm (`b4n1-enc`), Packagist (`b4n1/b4n1-enc`) 그리고 Maven 중앙(`com.b4n1:b4n1-enc`). 그만큼 Go 모듈에는 아직 버전 태그가 없으므로 `go get` 최신 커밋으로 확인됩니다.

---

## 🚀 빠른 시작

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

암호는 결코 인수가 아닙니다. `/proc/<pid>/cmdline` 모든 사용자가 읽을 수 있습니다. 환경을 활용하고, `B4N1_ENC_PASSPHRASE_FILE` (모드 0600) 또는 터미널 프롬프트.

---

## 🛡️ 기능

- **명령 하나**: `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **대형 파일도**: 10GB는 메모리에 남아 있지 않습니다(64KiB 프레임).
- **압축 후 암호화**: 암호화 전에 zstd가 실행되므로 봉인된 파일이 작아지고 원본 크기가 유출되지 않습니다.
- **정직**: 잘라내거나 편집한 파일은 거부됩니다. 문구가 입증되기 전에는 아무 것도 작성되지 않기 때문에 잘못된 문구는 결코 목적지를 파괴하지 않습니다.
- **공개 형식**: 형식이 문서화되어 있으며 표준 라이브러리를 사용하여 다른 언어에서 파일을 열 수 있습니다(`docs/manual.md`).

---

## 🖥 플랫폼 지원

| 플랫폼 | 아키텍처 |
|----------|---------------|
| **Linux** | x86_64, arm64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | x86_64, x86 |
| **macOS** | x86_64, arm64 |
| **Windows** | x86_64, x86 |

---

## 📚 문서

- [수동](../docs/manual.md) — 빠른 시작, 파일 형식, 각 레이어의 기능, 다른 언어에서 봉인된 파일 열기 및 그렇지 않은 사항.
- [예시](../examples/README.md) — 측정된 왕복 여행과 손으로 하나의 파일.

---

## 📄 라이선스

비즈니스 소스 라이선스 1.1 - [LICENSE] 참조](../LICENSE) 그리고 [EULA.txt](../EULA.txt). [THIRD-PARTY-NOTICES.txt의 제3자 고지사항](../THIRD-PARTY-NOTICES.txt).
