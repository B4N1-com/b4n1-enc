<?php

declare(strict_types=1);

// Load test: the class loads and declares a semver.
require_once __DIR__ . '/src/Client.php';

use B4n1Enc\Client;

if (!preg_match('/^\d+\.\d+\.\d+$/', Client::SDK_VERSION)) {
    fwrite(STDERR, "SDK_VERSION is not semver: " . Client::SDK_VERSION . "\n");
    exit(1);
}

echo 'ok b4n1-enc ' . Client::SDK_VERSION . "\n";
