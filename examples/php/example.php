<?php
// b4n1-enc: ask the engine its version and run the offline demo. No network.
require __DIR__ . '/../../sdks/php/src/Client.php';

use B4n1Enc\Client;

$client = new Client();
$version = trim($client->version());
if ($version === '') {
    throw new RuntimeException('the engine did not report a version');
}
$demo = trim($client->demo());
if ($demo === '') {
    throw new RuntimeException('the offline demo returned nothing');
}
$words = preg_split('/\s+/', $version);
echo 'b4n1-enc SDK ' . Client::SDK_VERSION . ' engine ' . end($words) . "\n";
