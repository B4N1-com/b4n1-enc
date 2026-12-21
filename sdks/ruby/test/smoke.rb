# frozen_string_literal: true

# Offline smoke test: no network, no install, just the resolved engine.

require "tmpdir"
require_relative "../lib/b4n1enc"

PASS = "frase-de-prueba-larga-42"

def check(checks, name)
  yield
  checks << [true, name]
rescue StandardError => e
  checks << [false, "#{name}: #{e.message}"]
end

checks = []
check(checks, "engine resolves for this platform") do
  raise "no engine resolved and no B4N1_ENC_BIN" unless B4n1Enc.binary
end

Dir.mktmpdir("b4n1-enc-ruby-") do |dir|
  src = File.join(dir, "carta.txt")
  File.write(src, "linea uno\nlinea dos\n")
  sealed = "#{src}.b4n1enc"
  client = B4n1Enc::Client.new(passphrase: PASS)

  check(checks, "reports the SDK version") do
    raise "wrong version" unless B4n1Enc::SDK_VERSION =~ /\A\d+\.\d+\.\d+\z/
  end
  check(checks, "version matches the engine") do
    raise "unexpected version: #{client.version}" unless client.version.include?("v#{B4n1Enc::SDK_VERSION}")
  end
  check(checks, "seal and open round trip") do
    client.seal(src)
    raise "no sealed file" unless File.exist?(sealed)
    raise "plaintext readable" if File.binread(sealed).include?("linea uno")

    out = File.join(dir, "vuelta.txt")
    client.open(sealed, out)
    raise "round trip differs" unless File.read(out) == "linea uno\nlinea dos\n"
  end
  check(checks, "inspect reports the v2 zstd header") do
    require "json"
    info = JSON.parse(client.inspect(sealed, json: true))
    raise "bad magic #{info['magic']}" unless info["magic"] == "B4N1ENC2"
    raise "bad compression" unless info["compression"] == "zstd"
  end
  check(checks, "wrong passphrase is refused") do
    bad = B4n1Enc::Client.new(passphrase: "frase-equivocada-999")
    begin
      bad.open(sealed, File.join(dir, "mal.txt"))
      raise "wrong passphrase was accepted"
    rescue RuntimeError => e
      raise "missing code: #{e.message}" unless e.message.include?("wrong-passphrase")
    end
  end
  check(checks, "demo succeeds offline") { raise "demo failed" unless client.demo.include?("TODO OK") }
  check(checks, "manual is served from inside the binary") do
    raise "no sections" unless client.docs =~ /quickstart/i
  end
  check(checks, "licenses print without any key") { raise "empty licenses" if client.licenses.empty? }
end

checks.each { |ok, name| puts "  #{ok ? '✓' : '✗'} #{name}" }
failed = checks.count { |ok, _| !ok }
puts "\nruby SDK: #{checks.size - failed} passed, #{failed} failed"
exit(failed.zero? ? 0 : 1)
