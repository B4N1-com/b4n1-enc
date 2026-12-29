"""b4n1-enc example 9: wrong passphrase fails."""
import subprocess, os, tempfile
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc"
d = tempfile.mkdtemp()
src = os.path.join(d, "plain.txt")
enc = os.path.join(d, "plain.txt.b4n1enc")
out = os.path.join(d, "opened.txt")
with open(src, "w") as f:
    f.write("hello")
env = {**os.environ, "B4N1_ENC_PASSPHRASE": "testpassphrase123"}
subprocess.run([BIN, "seal", src, enc, "--force"], capture_output=True, text=True, env=env)
env2 = {**os.environ, "B4N1_ENC_PASSPHRASE": "wrongpassphrase123"}
r = subprocess.run([BIN, "open", enc, out, "--force"], capture_output=True, text=True, env=env2)
print("exit (expect !=0):", r.returncode)
assert r.returncode != 0
print("OK")
