<p align="center">
  <img src="../b4n1enc_presentation.png" alt="b4n1-enc — Seal one file with a passphrase and open it anywhere." width="100%" />
</p>

<div align="center">

# 🔒 b4n1-enc

[English](../README.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Italiano](README.it.md) · [Português (BR)](README.pt-BR.md) · [Русский](README.ru.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [中文](README.zh-CN.md)

** Scellez un fichier avec une phrase secrète et ouvrez-le n'importe où. Un moteur précompilé, sept minces SDK emballages. Pas de coffre-fort, pas de démon, pas de réseau.**

[![License](https://img.shields.io/badge/license-BUSL--1.1-blue.svg)](../LICENSE)
[![PyPI](https://img.shields.io/pypi/v/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![PyPI downloads](https://img.shields.io/pypi/dm/b4n1-enc.svg)](https://pypi.org/project/b4n1-enc/)
[![Pepy downloads](https://img.shields.io/pepy/dt/b4n1-enc.svg)](https://pepy.tech/project/b4n1-enc)
[![NuGet](https://img.shields.io/nuget/v/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![NuGet downloads](https://img.shields.io/nuget/dt/b4n1-enc.svg)](https://www.nuget.org/packages/b4n1-enc)
[![RubyGems](https://img.shields.io/gem/v/b4n1-enc.svg)](https://rubygems.org/gems/b4n1-enc)
[![Go Reference](https://pkg.go.dev/badge/github.com/B4N1-com/b4n1-enc/sdks/go.svg)](https://pkg.go.dev/github.com/B4N1-com/b4n1-enc/sdks/go)

> **📖 Manuel complet — [docs/manual.md](../docs/manual.md)**

</div>

---

## 📦 Installation — 7 langues, 1 moteur

| Enregistrement | Langue | Emballer | Commande |
|----------|----------|---------|---------|
| **PyPI** | Python 3.8+ | `b4n1-enc` | `pip install b4n1-enc` |
| **NuGet** | .NET / C# | `b4n1-enc` | `dotnet add package b4n1-enc` |
| **RubyGems** | Ruby | `b4n1-enc` | `gem install b4n1-enc` |
| **Go** | Go 1.21+ | `b4n1-enc/sdks/go` | `go get github.com/B4N1-com/b4n1-enc/sdks/go` |

Chaque package utilise le **même moteur** (précompilé, aucun compilateur requis). Les SDK sont des wrappers minces qui génèrent le moteur de votre plate-forme. Il est téléchargé à partir du GitHub libération lors de la première utilisation et vérifié par rapport à son `SHA256SUMS`.

Pas encore publié : npm (`b4n1-enc`), Packagist (`b4n1/b4n1-enc`) et Maven Centrale (`com.b4n1:b4n1-enc`). Le Go le module n'a pas encore de balise de version, donc `go get` se résout au dernier commit.

---

## 🚀 Démarrage rapide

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

La phrase secrète n'est jamais un argument : `/proc/<pid>/cmdline` est lisible par chaque utilisateur. Utiliser l'environnement, `B4N1_ENC_PASSPHRASE_FILE` (mode 0600) ou l'invite du terminal.

---

## 🛡️ Ce que ça fait

- **Une commande** : `b4n1-enc seal informe.pdf` → `informe.pdf.b4n1enc`.
- **Fichiers volumineux également** : 10 Go ne restent jamais en mémoire – 64 Kio d'images.
- **Compresser, puis chiffrer** : zstd s'exécute avant le chiffrement, donc le fichier scellé est plus petit et la taille d'origine n'est pas divulguée.
- **Honnête** : un fichier coupé ou édité est rejeté ; une phrase fausse ne détruit jamais la destination car rien n'est écrit avant que la phrase ne soit prouvée.
- **Format ouvert** : le format est documenté, et un fichier peut être ouvert depuis un autre langage avec des bibliothèques standards (`docs/manual.md`).

---

## 🖥 Prise en charge de la plateforme

| Plate-forme | Architectures |
|----------|---------------|
| **Linux** | x86_64, bras64, x86 |
| **macOS** | x86_64, bras64 |
| **Windows** | x86_64, x86 |
| **macOS** | x86_64, bras64 |
| **Windows** | x86_64, x86 |

---

## 📚Documentations

- [Manuel](../docs/manual.md) — démarrage rapide, le format de fichier, ce que fait chaque couche, l'ouverture d'un fichier scellé à partir d'une autre langue et ce qu'il n'est pas.
- [Exemples](../examples/README.md) — un aller-retour mesuré et un fichier à la main.

---

## 📄 Licence

Licence Business Source 1.1 — voir [LICENCE](../LICENSE) et [EULA.SMS](../EULA.txt). Avis de tiers dans [THIRD-PARTY-NOTICES.txt](../THIRD-PARTY-NOTICES.txt).
