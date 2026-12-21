"""Basic smoke tests for the b4n1-enc Python SDK."""

import os
import stat
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from b4n1enc import EncClient, SDK_VERSION, get_b4n1enc_binary  # noqa: E402

PASS = "frase-de-prueba-larga-42"


def test_import():
    out = subprocess.run(
        [get_b4n1enc_binary(), "--version"], capture_output=True, text=True
    ).stdout
    assert SDK_VERSION in out, f"SDK {SDK_VERSION} vs engine {out!r}"


def test_version():
    c = EncClient(passphrase=PASS)
    v = c.version()
    assert "b4n1 enc" in v.lower() and SDK_VERSION in v, v


def test_seal_open_roundtrip():
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "carta.txt")
        body = "linea uno\nlinea dos\n"
        with open(src, "w") as f:
            f.write(body)
        c = EncClient(passphrase=PASS)
        c.seal(src)
        sealed = src + ".b4n1enc"
        assert os.path.isfile(sealed)
        raw = open(sealed, "rb").read()
        assert b"linea uno" not in raw, "plaintext readable inside the sealed file"
        out = os.path.join(d, "vuelta.txt")
        c.open(sealed, out)
        assert open(out).read() == body


def test_inspect_json():
    import json as _json
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "dato.txt")
        with open(src, "w") as f:
            f.write("la misma frase repetida " * 200)
        EncClient(passphrase=PASS).seal(src)
        info = _json.loads(EncClient().inspect(src + ".b4n1enc", json_output=True))
        assert info["magic"] == "B4N1ENC2"
        assert info["compression"] == "zstd"
        assert info["kdf"]["algo"] == "argon2id"


def test_wrong_passphrase_is_refused():
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "secreto.txt")
        with open(src, "w") as f:
            f.write("contenido\n")
        EncClient(passphrase=PASS).seal(src)
        try:
            EncClient(passphrase="frase-equivocada-999").open(
                src + ".b4n1enc", os.path.join(d, "mal.txt")
            )
            raise AssertionError("wrong passphrase was accepted")
        except RuntimeError as e:
            assert "wrong-passphrase" in str(e), str(e)
        assert not os.path.exists(os.path.join(d, "mal.txt"))


def test_passphrase_file():
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, "carta.txt")
        with open(src, "w") as f:
            f.write("hola\n")
        pf = os.path.join(d, "phrase.txt")
        with open(pf, "w") as f:
            f.write(PASS + "\n")
        os.chmod(pf, stat.S_IRUSR | stat.S_IWUSR)
        EncClient(passphrase_file=pf).seal(src)
        out = os.path.join(d, "vuelta.txt")
        EncClient(passphrase_file=pf).open(src + ".b4n1enc", out)
        assert open(out).read() == "hola\n"


def test_docs_and_licenses():
    c = EncClient(passphrase=PASS)
    assert "quickstart" in c.docs().lower()
    assert c.docs("quickstart").strip()
    assert c.licenses().strip()


def test_demo():
    demo = EncClient(passphrase=PASS).demo()
    assert "TODO OK" in demo, demo


if __name__ == "__main__":
    test_import()
    test_version()
    test_seal_open_roundtrip()
    test_inspect_json()
    test_wrong_passphrase_is_refused()
    test_passphrase_file()
    test_docs_and_licenses()
    test_demo()
    print("All SDK tests passed.")
