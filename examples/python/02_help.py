"""b4n1-enc example 2: help."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc"
r = subprocess.run([BIN, "--help"], capture_output=True, text=True)
print("help lines:", len((r.stdout or r.stderr).splitlines()))
print("OK")
