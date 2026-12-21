"""b4n1-enc SDK — seal one file with a passphrase, open it anywhere.

Thin Python wrapper around the b4n1-enc binary. The wheel resolves the engine
for the supported platforms at import time (release asset, verified by SHA-256
and cached). No cryptographic logic lives here: every call is a spawn into the
binary, so a fix in the engine reaches every language at once.

Overrides:
    B4N1_ENC_BIN=/path/to/b4n1-enc            exact binary, wins always
    B4N1ENC_BIN_PATH=/path/to/b4n1-enc        same, alias kept for callers

The passphrase never travels in argv. Pass it as a keyword argument (the
wrapper puts it in the child's environment) or leave it out to let the engine
read B4N1_ENC_PASSPHRASE / B4N1_ENC_PASSPHRASE_FILE.

Quick start:
    from b4n1enc import EncClient

    client = EncClient(passphrase="a long phrase you will not forget")
    client.seal("informe.pdf")                 # -> informe.pdf.b4n1enc
    client.open("informe.pdf.b4n1enc")         # -> informe.pdf
    print(client.inspect("informe.pdf.b4n1enc", json_output=True))

CLI usage:
    python -m b4n1enc --help
"""

import os
import subprocess

from .binary import (
    get_b4n1enc_binary,
    get_b4n1enc_version,
    run,
)

SDK_VERSION = "0.2.0"

__version__ = SDK_VERSION
__author__ = "Bani Montoya"
__email__ = "banimontoya@gmail.com"

__all__ = [
    "get_b4n1enc_binary",
    "get_b4n1enc_version",
    "run",
    "EncClient",
]


class EncClient:
    """High-level client wrapping the b4n1-enc binary."""

    def __init__(self, binary_path: str = None, passphrase: str = None,
                 passphrase_file: str = None):
        self._binary = binary_path or get_b4n1enc_binary()
        if not self._binary:
            raise RuntimeError(
                "b4n1-enc binary not found. Set B4N1_ENC_BIN or install "
                "the binary."
            )
        self._passphrase = passphrase
        self._passphrase_file = passphrase_file

    def _env(self, passphrase=None, passphrase_file=None) -> dict:
        env = dict(os.environ)
        phrase = passphrase if passphrase is not None else self._passphrase
        pfile = passphrase_file if passphrase_file is not None else self._passphrase_file
        if phrase is not None:
            env["B4N1_ENC_PASSPHRASE"] = phrase
        if pfile is not None:
            env["B4N1_ENC_PASSPHRASE_FILE"] = pfile
        return env

    def _run(self, args, env=None, timeout=600):
        r = subprocess.run(
            [self._binary] + list(args),
            capture_output=True,
            text=True,
            env=env if env is not None else self._env(),
            timeout=timeout,
        )
        return r

    def _text(self, args, env=None) -> str:
        r = self._run(args, env=env)
        return (r.stdout or r.stderr).strip()

    def _call(self, args, env=None) -> str:
        """Run a verb that must succeed; raise on refusal with the engine's code."""
        r = self._run(args, env=env)
        out = (r.stdout or r.stderr).strip()
        if r.returncode != 0:
            raise RuntimeError(out or "b4n1-enc refused the request")
        return out

    def version(self) -> str:
        return self._text(["--version"])

    def help(self) -> str:
        return self._text(["--help"])

    def licenses(self) -> str:
        return self._text(["licenses"])

    def demo(self) -> str:
        return self._text(["demo"])

    def docs(self, section=None, list_sections=False) -> str:
        if list_sections:
            return self._text(["docs", "--list"])
        if section:
            return self._text(["docs", "--section", section])
        return self._text(["docs"])

    def inspect(self, path, json_output=False) -> str:
        args = ["inspect", str(path)] + (["--json"] if json_output else [])
        return self._text(args)

    def _crypt(self, verb, input_path, output_path=None, force=False,
               passphrase=None, passphrase_file=None) -> str:
        args = [verb, str(input_path)]
        if output_path is not None:
            args.append(str(output_path))
        if force:
            args.append("--force")
        env = self._env(passphrase=passphrase, passphrase_file=passphrase_file)
        return self._call(args, env=env)

    def seal(self, input_path, output_path=None, force=False,
             passphrase=None, passphrase_file=None) -> str:
        return self._crypt("seal", input_path, output_path, force,
                           passphrase, passphrase_file)

    def open(self, input_path, output_path=None, force=False,
             passphrase=None, passphrase_file=None) -> str:
        return self._crypt("open", input_path, output_path, force,
                           passphrase, passphrase_file)
