"""b4n1-enc example 8: inspect sealed file."""
import subprocess, os, tempfile
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc"
d = tempfile.mkdtemp()
src = os.path.join(d, "plain.txt")
enc = os.path.join(d, "plain.txt.b4n1enc")
with open(src, "w") as f:
    f.write("hello")
env = {**os.environ, "B4N1_ENC_PASSPHRASE": "testpassphrase123"}
subprocess.run([BIN, "seal", src, enc, "--force"], capture_output=True, text=True, env=env)
r = subprocess.run([BIN, "inspect", enc, "--json"], capture_output=True, text=True)
print("inspect:", (r.stdout or r.stderr).strip()[:120])
print("OK")
