"""b4n1-enc example 3: demo."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc"
r = subprocess.run([BIN, "demo"], capture_output=True, text=True)
print("demo:", (r.stdout or r.stderr).strip()[:120])
print("OK")
