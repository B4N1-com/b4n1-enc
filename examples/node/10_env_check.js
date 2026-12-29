'use strict';
const fs = require('fs');
const BIN = process.env.B4N1ENC_BIN || '/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc';
console.log('binary exists:', fs.existsSync(BIN));
console.assert(fs.existsSync(BIN));
console.log('OK');
