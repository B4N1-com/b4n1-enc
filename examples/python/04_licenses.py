"""b4n1-enc example 4: licenses."""
import subprocess
BIN = "/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc"
r = subprocess.run([BIN, "licenses"], capture_output=True, text=True)
print("licenses lines:", len((r.stdout or r.stderr).splitlines()))
print("OK")
