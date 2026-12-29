"""b4n1-enc example 7: seal and open a file."""
import subprocess, os, tempfile
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc"
d = tempfile.mkdtemp()
src = os.path.join(d, "plain.txt")
enc = os.path.join(d, "plain.txt.b4n1enc")
out = os.path.join(d, "opened.txt")
with open(src, "w") as f:
    f.write("hello secret")
env = {**os.environ, "B4N1_ENC_PASSPHRASE": "testpassphrase123"}
r = subprocess.run([BIN, "seal", src, enc, "--force"], capture_output=True, text=True, env=env)
print("seal exit:", r.returncode)
r2 = subprocess.run([BIN, "open", enc, out, "--force"], capture_output=True, text=True, env=env)
print("open exit:", r2.returncode)
with open(out) as f:
    print("content:", f.read())
assert open(out).read() == "hello secret"
print("OK")
