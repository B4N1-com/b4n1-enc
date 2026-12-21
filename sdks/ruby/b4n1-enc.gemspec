# frozen_string_literal: true

require_relative "lib/b4n1enc"

Gem::Specification.new do |spec|
  spec.name          = "b4n1-enc"
  spec.version       = B4n1Enc::SDK_VERSION
  spec.authors       = ["Bani Montoya"]
  spec.summary       = "Seal a file with a passphrase and open it anywhere: thin Ruby wrapper around the b4n1-enc binary."
  spec.homepage      = "https://b4n1.com"
  spec.license       = "BUSL-1.1"
  spec.required_ruby_version = ">= 3.0"

  spec.files = Dir["lib/**/*.rb", "README.md", "LICENSE", "EULA.txt"]
  spec.require_paths = ["lib"]

  spec.metadata = {
    "source_code_uri" => "https://b4n1.com",
    "eula" => "EULA.txt"
  }
end
