'use strict';

/**
 * b4n1-enc SDK — seal one file with a passphrase, open it anywhere, Node wrapper.
 *
 * Every call is a thin spawn into the `b4n1-enc` binary resolved from the
 * release asset (verified by SHA-256 and cached). No cryptographic logic lives
 * here, so a fix in the engine reaches every language at once.
 *
 * The passphrase never travels in argv: pass it as `passphrase` (the wrapper
 * puts it in the child's environment) or let the engine read
 * B4N1_ENC_PASSPHRASE / B4N1_ENC_PASSPHRASE_FILE.
 *
 * Override the engine: B4N1_ENC_BIN=/path/to/b4n1-enc (alias B4N1ENC_BIN_PATH)
 */

const { spawnSync, execFileSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

const SDK_VERSION = '0.2.1';

const BINARIES = {
  'linux-x64': 'b4n1enc-linux-amd64',
  'linux-arm64': 'b4n1enc-linux-arm64',
  'linux-ia32': 'b4n1enc-linux-ia32',
  'darwin-x64': 'b4n1enc-macos-x64',
  'darwin-arm64': 'b4n1enc-macos-arm64',
  'win32-x64': 'b4n1enc-windows-amd64.exe',
  'win32-ia32': 'b4n1enc-windows-ia32.exe',
};

function platformBinaryName() {
  return BINARIES[`${process.platform}-${process.arch}`] || null;
}

/** Absolute path of the engine. Throws a typed failure when none resolves. */
function getBinary() {
  const override = process.env.B4N1_ENC_BIN || process.env.B4N1ENC_BIN_PATH;
  if (override) {
    if (!fs.existsSync(override)) {
      throw new Error(`enc-binary-not-found: B4N1_ENC_BIN=${override} does not exist`);
    }
    return override;
  }
  const resolver = path.join(__dirname, 'lib', 'resolver.js');
  const script =
    `require(${JSON.stringify(resolver)}).resolve()` +
    `.then((p) => process.stdout.write(p))` +
    `.catch((e) => { process.stderr.write(String(e.message || e)); process.exit(1); });`;
  try {
    return execFileSync(process.execPath, ['-e', script], {
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'pipe'],
    }).trim();
  } catch (e) {
    const detail = (e.stderr || '').toString().trim() || String(e.message || e);
    throw new Error(detail);
  }
}

/** Run the engine and return { status, stdout, stderr }. */
function run(args, options = {}) {
  const binary = options.binary || getBinary();
  const env = options.env ? { ...process.env, ...options.env } : process.env;
  const result = spawnSync(binary, args, {
    encoding: 'utf8',
    env,
    timeout: (options.timeoutSeconds || 600) * 1000,
  });
  if (result.error) throw result.error;
  return { status: result.status, stdout: result.stdout || '', stderr: result.stderr || '' };
}

function envFor(passphrase, passphraseFile, options) {
  const env = { ...(options.env || {}) };
  if (passphrase) env.B4N1_ENC_PASSPHRASE = passphrase;
  if (passphraseFile) env.B4N1_ENC_PASSPHRASE_FILE = passphraseFile;
  return { env };
}

class EncClient {
  constructor(binaryPath, options = {}) {
    this.binary = binaryPath || getBinary();
    if (!this.binary) {
      throw new Error('b4n1-enc engine not found. Set B4N1_ENC_BIN or install the binary.');
    }
    this.passphrase = options.passphrase;
    this.passphraseFile = options.passphraseFile;
  }

  _text(args, options = {}) {
    const r = run(args, { binary: this.binary, ...options });
    return (r.stdout || r.stderr).trim();
  }

  _call(args, options = {}) {
    const r = run(args, { binary: this.binary, ...options });
    const out = (r.stdout || r.stderr).trim();
    if (r.status !== 0) throw new Error(out || 'b4n1-enc refused the request');
    return out;
  }

  version() { return this._text(['--version']); }
  help() { return this._text(['--help']); }
  licenses() { return this._text(['licenses']); }
  demo() { return this._text(['demo']); }
  docs(section, listSections = false) {
    if (listSections) return this._text(['docs', '--list']);
    return this._text(section ? ['docs', '--section', section] : ['docs']);
  }
  inspect(file, json = false) {
    return this._text(json ? ['inspect', file, '--json'] : ['inspect', file]);
  }

  _crypt(verb, input, output, opts = {}) {
    const args = [verb, input];
    if (output) args.push(output);
    if (opts.force) args.push('--force');
    const phrase = opts.passphrase !== undefined ? opts.passphrase : this.passphrase;
    const pfile = opts.passphraseFile !== undefined ? opts.passphraseFile : this.passphraseFile;
    return this._call(args, envFor(phrase, pfile, opts));
  }

  seal(input, output, opts = {}) {
    return this._crypt('seal', input, output, opts);
  }

  open(input, output, opts = {}) {
    return this._crypt('open', input, output, opts);
  }
}

module.exports = { EncClient, getBinary, run, SDK_VERSION };
