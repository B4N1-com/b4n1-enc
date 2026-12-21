"""b4n1-enc: ask the engine its version and run the offline demo. No network."""

import b4n1enc
from b4n1enc import EncClient

client = EncClient()
version = client.version()
assert version.strip(), "the engine did not report a version"

demo = client.demo()
assert demo.strip(), "the offline demo returned nothing"

print("b4n1-enc SDK", b4n1enc.SDK_VERSION, "engine", version.strip().split()[-1])
