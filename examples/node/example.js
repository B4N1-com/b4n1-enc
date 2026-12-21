// b4n1-enc: ask the engine its version and run the offline demo. No network.
let sdk;
try {
  sdk = require('b4n1-enc');
} catch (error) {
  sdk = require('../../sdks/node');
}
const { EncClient, SDK_VERSION } = sdk;

const client = new EncClient();
const version = client.version().trim();
if (!version) throw new Error('the engine did not report a version');

const demo = client.demo().trim();
if (!demo) throw new Error('the offline demo returned nothing');

console.log('b4n1-enc SDK', SDK_VERSION, 'engine', version.split(/\s+/).pop());
