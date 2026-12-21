'use strict';

// Wrapper load test: the module loads and declares a semver.
const assert = require('node:assert');
const { EncClient, SDK_VERSION } = require('./index.js');

assert.match(SDK_VERSION, /^\d+\.\d+\.\d+$/, 'SDK_VERSION must be semver');
assert.strictEqual(typeof EncClient, 'function', 'EncClient must be exported');
console.log(`ok b4n1-enc ${SDK_VERSION}`);
