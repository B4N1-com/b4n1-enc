"""Binary resolution for the b4n1-enc SDK."""

import os
import platform
import subprocess
import sys
from pathlib import Path
from typing import Optional

_PLATFORM_BINARIES = {
    ("linux", "x86_64"): "b4n1enc-linux-amd64",
    ("linux", "aarch64"): "b4n1enc-linux-arm64",
    ("linux", "x86"): "b4n1enc-linux-ia32",
    ("linux", "i686"): "b4n1enc-linux-ia32",
    ("darwin", "x86_64"): "b4n1enc-macos-x64",
    ("darwin", "arm64"): "b4n1enc-macos-arm64",
    ("windows", "AMD64"): "b4n1enc-windows-amd64.exe",
    ("windows", "x86"): "b4n1enc-windows-ia32.exe",
    ("windows", "i686"): "b4n1enc-windows-ia32.exe",
}


def _get_platform_binary_name() -> Optional[str]:
    key = (sys.platform, platform.machine())
    return _PLATFORM_BINARIES.get(key)


def _from_release() -> Optional[str]:
    """Descarga/cachea el motor desde el release (entrega sin binario, §10m).

    El paquete ya no empotra binario: `_resolve` baja el asset del tag
    v<version>, verifica su SHA-256 contra el SHA256SUMS del mismo tag y lo
    cachea. Devuelve None cuando no hay version declarada (el llamador sigue
    con la busqueda legacy).
    """
    try:
        from . import __version__ as _v
        from ._resolve import resolve
        return resolve(_v)
    except Exception:
        return None


def get_b4n1enc_binary() -> Optional[str]:
    """Resolve the b4n1-enc binary path.

    Resolution order:
    1. B4N1_ENC_BIN / B4N1ENC_BIN_PATH env var (exact path, wins)
    2. Release asset cached by `_resolve` (verified against SHA256SUMS)
    3. Bundled binary in bin/ (legacy packages)
    4. B4N1ENC_BINARY env var
    5. Common install locations + PATH
    """
    for var in ("B4N1_ENC_BIN", "B4N1ENC_BIN_PATH"):
        if var in os.environ:
            env_path = os.environ[var]
            if os.path.exists(env_path) and os.access(env_path, os.X_OK):
                return env_path

    # 2. el release (entrega sin binario): asset del tag v<version>, verificado
    #    contra su SHA256SUMS y cacheado. B4N1_ENC_BIN manda sobre esto porque
    #    `resolve()` lo consulta primero.
    resolved = _from_release()
    if resolved and os.path.isfile(resolved) and os.access(resolved, os.X_OK):
        return resolved

    bin_name = _get_platform_binary_name()
    if bin_name:
        bundled = Path(__file__).parent / "bin" / bin_name
        if bundled.exists() and os.access(bundled, os.X_OK):
            return str(bundled)

    env_binary = os.getenv("B4N1ENC_BINARY")
    if env_binary and os.path.isfile(env_binary) and os.access(env_binary, os.X_OK):
        return env_binary

    possible = [
        str(Path.home() / ".local/bin/b4n1enc"),
        str(Path.home() / ".b4n1enc/bin/b4n1enc"),
        "/usr/local/bin/b4n1enc",
        "/usr/bin/b4n1enc",
    ]
    for d in os.environ.get("PATH", "").split(":"):
        possible.append(os.path.join(d, "b4n1enc"))

    for loc in possible:
        if os.path.isfile(loc) and os.access(loc, os.X_OK):
            return loc

    return None


def get_b4n1enc_version() -> Optional[str]:
    """Get the version of the resolved b4n1-enc binary."""
    binary = get_b4n1enc_binary()
    if not binary:
        return None
    try:
        result = subprocess.run(
            [binary, "--version"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        return result.stdout.strip() or result.stderr.strip()
    except Exception:
        return None


def run(*args, **kwargs):
    """Run the b4n1-enc binary with the given arguments.

    Returns a subprocess.CompletedProcess. Raises RuntimeError if the
    binary cannot be resolved.
    """
    binary = get_b4n1enc_binary()
    if not binary:
        raise RuntimeError(
            "b4n1-enc binary not found. Set B4N1_ENC_BIN or install "
            "the binary. See: https://github.com/B4N1-com/b4n1-enc"
        )
    return subprocess.run([binary] + list(args), **kwargs)