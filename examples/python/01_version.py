"""b4n1-enc example 1: version."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc"
r = subprocess.run([BIN, "--version"], capture_output=True, text=True)
print("version:", (r.stdout or r.stderr).strip())
assert (r.stdout or r.stderr).strip()
print("OK")
