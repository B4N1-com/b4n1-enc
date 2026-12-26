# Release history — b4n1-enc

The current release is **0.2.2**. Every language package on every channel
carries the same version and downloads the prebuilt engine for its platform on
first use, so nothing is compiled on the client machine.

## 0.2.2 — 2026-12-26

- Engine binaries for all supported platforms are now published as single
  self-contained files (no plugin folders beside them).
- Wrapper version aligned across the seven language packages.

## 0.2.1 — 2026-12-22

- Unified offline licensing: the engine accepts licences signed with Ed25519
  or ML-DSA (post-quantum) through the same key ring.
- Added `license` commands to inspect the status and verify a licence.
- Rebuilt engine binaries for all supported platforms.

## 0.2.0 — 2026-12-21

- First public release of the seven-language SDK family: Python, JavaScript,
  Ruby, PHP, Java, C# and Go.
- Sealed files are compressed before encryption (zstd), and a large file is
  processed frame by frame so it never sits in memory.
- Files written by the earlier format (v1) still open; new files use the v2
  header.
- Wrong passphrase, truncated file or edited frame is rejected with a typed
  error.
- Precompiled engine for Linux (x86_64, arm64, x86), macOS (x86_64, arm64) and
  Windows (x86_64, x86), fetched from the GitHub release and verified by
  SHA-256.
