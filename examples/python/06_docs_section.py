"""b4n1-enc example 6: docs section."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc"
r = subprocess.run([BIN, "docs", "--section", "quickstart"], capture_output=True, text=True)
print("section lines:", len((r.stdout or r.stderr).splitlines()))
print("OK")
