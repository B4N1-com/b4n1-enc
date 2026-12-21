<?php

declare(strict_types=1);

// Offline smoke test: no network, no install, just the resolved engine.

require __DIR__ . '/../src/Client.php';

use B4n1Enc\Client;

$checks = [];
function check(array &$checks, string $name, callable $probe): void
{
    try {
        $probe();
        $checks[] = [true, $name];
    } catch (Throwable $e) {
        $checks[] = [false, $name . ': ' . $e->getMessage()];
    }
}

function assertTrue(bool $condition, string $message): void
{
    if (!$condition) {
        throw new RuntimeException($message);
    }
}

check($checks, 'engine resolves for this platform', function (): void {
    assertTrue(Client::resolveBinary() !== null, 'no engine resolved and no B4N1_ENC_BIN');
});

$dir = sys_get_temp_dir() . '/b4n1-enc-php-' . getmypid();
mkdir($dir);
$src = $dir . '/carta.txt';
file_put_contents($src, "linea uno\nlinea dos\n");
$sealed = $src . '.b4n1enc';
$client = new Client(null, 'frase-de-prueba-larga-42');

check($checks, 'reports the SDK version', function (): void {
    assertTrue(preg_match('/^\d+\.\d+\.\d+$/', Client::SDK_VERSION) === 1, 'wrong version');
});

check($checks, 'version matches the engine', function () use ($client): void {
    assertTrue(str_contains($client->version(), 'v' . Client::SDK_VERSION), $client->version());
});

check($checks, 'seal and open round trip', function () use ($client, $src, $sealed, $dir): void {
    $client->seal($src);
    assertTrue(is_file($sealed), 'no sealed file');
    assertTrue(!str_contains(file_get_contents($sealed), 'linea uno'), 'plaintext readable');
    $out = $dir . '/vuelta.txt';
    $client->open($sealed, $out);
    assertTrue(file_get_contents($out) === "linea uno\nlinea dos\n", 'round trip differs');
});

check($checks, 'inspect reports the v2 zstd header', function () use ($client, $sealed): void {
    $info = json_decode($client->inspect($sealed, true), true);
    assertTrue(($info['magic'] ?? '') === 'B4N1ENC2', 'bad magic');
    assertTrue(($info['compression'] ?? '') === 'zstd', 'bad compression');
});

check($checks, 'wrong passphrase is refused', function () use ($sealed, $dir): void {
    $bad = new Client(null, 'frase-equivocada-999');
    $threw = false;
    try {
        $bad->open($sealed, $dir . '/mal.txt');
    } catch (RuntimeException $e) {
        $threw = str_contains($e->getMessage(), 'wrong-passphrase');
    }
    assertTrue($threw, 'wrong passphrase was accepted');
});

check($checks, 'demo succeeds offline', function () use ($client): void {
    assertTrue(str_contains($client->demo(), 'TODO OK'), 'demo failed');
});

check($checks, 'manual is served from inside the binary', function () use ($client): void {
    assertTrue(preg_match('/quickstart/i', $client->docs()) === 1, 'no sections');
});

check($checks, 'licenses print without any key', function () use ($client): void {
    assertTrue($client->licenses() !== '', 'empty licenses');
});

array_map('unlink', glob($dir . '/*'));
rmdir($dir);

foreach ($checks as [$ok, $name]) {
    echo '  ' . ($ok ? '✓' : '✗') . ' ' . $name . "\n";
}
$failed = count(array_filter($checks, fn($c) => !$c[0]));
echo "\nphp SDK: " . (count($checks) - $failed) . " passed, $failed failed\n";
exit($failed === 0 ? 0 : 1);
