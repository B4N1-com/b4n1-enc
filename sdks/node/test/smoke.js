'use strict';

// Offline smoke test: no network, no install, just the resolved engine.

const assert = require('node:assert');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { EncClient, getBinary, SDK_VERSION } = require('../index.js');

const PASS = 'frase-de-prueba-larga-42';
const checks = [];
function check(name, fn) {
  try {
    fn();
    checks.push(['ok', name]);
  } catch (error) {
    checks.push(['fail', `${name}: ${error.message}`]);
  }
}

check('engine resolves for this platform', () => {
  assert.ok(getBinary(), 'no engine resolved and no B4N1_ENC_BIN');
});

const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'b4n1-enc-node-'));
const src = path.join(dir, 'carta.txt');
fs.writeFileSync(src, 'linea uno\nlinea dos\n');
const sealed = `${src}.b4n1enc`;
const client = new EncClient(null, { passphrase: PASS });

check('reports the SDK version', () => {
  assert.strictEqual(SDK_VERSION, require('../package.json').version);
});

check('version matches the engine', () => {
  assert.ok(client.version().includes(SDK_VERSION), client.version());
});

check('seal and open round trip', () => {
  client.seal(src);
  assert.ok(fs.existsSync(sealed));
  assert.ok(!fs.readFileSync(sealed, 'utf8').includes('linea uno'));
  const out = path.join(dir, 'vuelta.txt');
  client.open(sealed, out);
  assert.strictEqual(fs.readFileSync(out, 'utf8'), 'linea uno\nlinea dos\n');
});

check('inspect reports the v2 zstd header', () => {
  const info = JSON.parse(client.inspect(sealed, true));
  assert.strictEqual(info.magic, 'B4N1ENC2');
  assert.strictEqual(info.compression, 'zstd');
});

check('wrong passphrase is refused', () => {
  const bad = new EncClient(null, { passphrase: 'frase-equivocada-999' });
  assert.throws(() => bad.open(sealed, path.join(dir, 'mal.txt')), /wrong-passphrase/);
});

check('demo succeeds offline', () => {
  assert.match(client.demo(), /TODO OK/);
});

check('manual is served from inside the binary', () => {
  assert.match(client.docs(), /quickstart/i);
});

check('licenses print without any key', () => {
  assert.ok(client.licenses().length > 0);
});

fs.rmSync(dir, { recursive: true, force: true });

const failed = checks.filter(([state]) => state === 'fail');
for (const [state, name] of checks) {
  console.log(`  ${state === 'ok' ? '✓' : '✗'} ${name}`);
}
console.log(`\nnode SDK: ${checks.length - failed.length} passed, ${failed.length} failed`);
process.exit(failed.length === 0 ? 0 : 1);
