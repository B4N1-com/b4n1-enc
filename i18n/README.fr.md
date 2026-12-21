<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Sceller un fichier avec une phrase et l'ouvrir partout." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

**Scellez un fichier avec une phrase et ouvrez-le n'importe où. Un moteur précompilé, sept fines enveloppes SDK. Sans coffre, sans service, sans réseau.**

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

> **📖 Manuel complet — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 Installation — 7 langages, 1 moteur

| Registre | Langage | Paquet | Commande |
|----------|----------|---------|---------|
| **PyPI** | Python 3.10+ | `b4n1-enc` | `pip install b4n1-enc` |
| **npm** | Node.js 18+ | `b4n1-enc` | `npm install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Packagist** | PHP 8.1+ | `b4n1/b4n1-enc` | `composer require b4n1/b4n1-enc` |
| **Maven Central** | Java 11+ | `com.b4n1:b4n1-enc` | ajoutez la dépendance Maven |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Les sept paquets utilisent le **même moteur** (précompilé, aucun compilateur requis). Les SDK sont de fines enveloppes qui lancent le moteur de votre plateforme. Il est téléchargé depuis la version GitHub au premier appel et vérifié par `SHA256SUMS`.

---

## 🚀 Démarrage rapide

```bash
export B4N1_ENC_PASSPHRASE='une longue phrase que vous n oublierez pas'
b4n1-enc seal informe.pdf            # -> informe.pdf.b4n1enc
b4n1-enc open informe.pdf.b4n1enc    # -> informe.pdf
b4n1-enc inspect informe.pdf.b4n1enc --json
```

La phrase n'est jamais un argument : `/proc/<pid>/cmdline` est lisible par tous. Utilisez l'environnement, `B4N1_ENC_PASSPHRASE_FILE` (mode 0600) ou la question au terminal.

---

## 🛡️ Ce qu'il fait

- **Une commande** : `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Gros fichiers aussi** : 10 Go ne tiennent pas en mémoire — trames de 64 Kio.
- **Compresser, puis chiffrer** : zstd avant le chiffrement, le fichier scellé est plus petit et la taille d'origine n'est pas révélée.
- **Honnête** : un fichier coupé ou modifié est rejeté ; une mauvaise phrase ne détruit jamais la destination.
- **Format ouvert** : documenté, ouvrable depuis un autre langage avec des bibliothèques standard (`docs/manual.md`).

---

## 🖥 Plateformes

Linux (x86_64, arm64, x86) · macOS (x86_64, arm64) · Windows (x86_64, x86).

---

## 📄 Licence

Business Source License 1.1 — voir [LICENSE](../LICENSE) et [EULA.txt](../EULA.txt).
