# frozen_string_literal: true

# b4n1-enc SDK — seal one file with a passphrase, open it anywhere, Ruby wrapper.
#
# Every call is a thin spawn into the `b4n1-enc` binary resolved from the
# release asset (verified by SHA-256 and cached). No cryptographic logic lives
# here, so a fix in the engine reaches every language at once.
#
#   require "b4n1enc"
#   client = B4n1Enc::Client.new(passphrase: "a long phrase you will not forget")
#   client.seal("informe.pdf")
#   client.open("informe.pdf.b4n1enc")
#
# The passphrase never travels in argv: it goes in the child's environment.
# Override the engine with B4N1_ENC_BIN (alias B4N1ENC_BIN_PATH).

require "open3"
require_relative "resolver"

module B4n1Enc
  SDK_VERSION = "0.2.0"

  BINARIES = {
    ["linux", "x86_64"] => "b4n1enc-linux-amd64",
    ["linux", "aarch64"] => "b4n1enc-linux-arm64",
    ["linux", "i686"] => "b4n1enc-linux-ia32",
    ["darwin", "x86_64"] => "b4n1enc-macos-x64",
    ["darwin", "arm64"] => "b4n1enc-macos-arm64",
    ["mingw32", "x86_64"] => "b4n1enc-windows-amd64.exe",
    ["mingw32", "i686"] => "b4n1enc-windows-ia32.exe"
  }.freeze

  def self.binary
    B4n1EncResolver.binary_path
  end

  class Client
    def initialize(binary_path = nil, passphrase: nil, passphrase_file: nil)
      @binary = binary_path || B4n1Enc.binary
      raise "b4n1-enc engine not found. Set B4N1_ENC_BIN." unless @binary

      @passphrase = passphrase
      @passphrase_file = passphrase_file
    end

    def version = text("--version")
    def help = text("--help")
    def licenses = text("licenses")
    def demo = text("demo")

    def docs(section: nil, list: false)
      return text("docs", "--list") if list
      return text("docs") if section.nil?

      text("docs", "--section", section)
    end

    def inspect(path, json: false)
      text("inspect", path, *(json ? ["--json"] : []))
    end

    def seal(input, output = nil, force: false, passphrase: nil, passphrase_file: nil)
      crypt("seal", input, output, force: force, passphrase: passphrase,
            passphrase_file: passphrase_file)
    end

    def open(input, output = nil, force: false, passphrase: nil, passphrase_file: nil)
      crypt("open", input, output, force: force, passphrase: passphrase,
            passphrase_file: passphrase_file)
    end

    private

    def env_for(passphrase, passphrase_file)
      phrase = passphrase.nil? ? @passphrase : passphrase
      pfile = passphrase_file.nil? ? @passphrase_file : passphrase_file
      env = {}
      env["B4N1_ENC_PASSPHRASE"] = phrase unless phrase.nil?
      env["B4N1_ENC_PASSPHRASE_FILE"] = pfile unless pfile.nil?
      env
    end

    def text(*args)
      stdout, stderr, _status = Open3.capture3(@binary, *args)
      (stdout.empty? ? stderr : stdout).strip
    end

    def crypt(verb, input, output, force:, passphrase:, passphrase_file:)
      args = [verb, input]
      args << output.to_s unless output.nil?
      args << "--force" if force
      stdout, stderr, status = Open3.capture3(env_for(passphrase, passphrase_file), @binary, *args)
      out = (stdout.empty? ? stderr : stdout).strip
      raise out if !status.success?

      out
    end
  end
end
