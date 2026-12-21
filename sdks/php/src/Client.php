<?php

declare(strict_types=1);

/**
 * b4n1-enc SDK — seal one file with a passphrase, open it anywhere, PHP wrapper.
 *
 * Every call is a thin spawn into the `b4n1-enc` binary resolved from the
 * release asset (verified by SHA-256 and cached). No cryptographic logic lives
 * here, so a fix in the engine reaches every language at once.
 *
 *   require 'vendor/autoload.php';
 *   $client = new B4n1Enc\Client(null, 'a long phrase you will not forget');
 *   $client->seal('informe.pdf');
 *   $client->open('informe.pdf.b4n1enc');
 *
 * The passphrase never travels in argv: it goes in the child's environment.
 * Override the engine with B4N1_ENC_BIN (alias B4N1ENC_BIN_PATH).
 */

namespace B4n1Enc;

require_once __DIR__ . '/Resolver.php';

final class Client
{
    public const SDK_VERSION = '0.2.0';

    private string $binary;
    private ?string $passphrase;
    private ?string $passphraseFile;

    public function __construct(?string $binaryPath = null, ?string $passphrase = null,
                                ?string $passphraseFile = null)
    {
        $binary = $binaryPath ?? self::resolveBinary();
        if ($binary === null || !is_executable($binary)) {
            throw new \RuntimeException(
                'b4n1-enc engine not found. Set B4N1_ENC_BIN.'
            );
        }
        $this->binary = $binary;
        $this->passphrase = $passphrase;
        $this->passphraseFile = $passphraseFile;
    }

    public static function resolveBinary(): ?string
    {
        return Resolver::binaryPath();
    }

    public function version(): string { return $this->text('--version'); }
    public function help(): string { return $this->text('--help'); }
    public function licenses(): string { return $this->text('licenses'); }
    public function demo(): string { return $this->text('demo'); }

    public function docs(?string $section = null, bool $list = false): string
    {
        if ($list) { return $this->text('docs', '--list'); }
        return $this->text('docs', ...($section !== null ? ['--section', $section] : []));
    }

    public function inspect(string $path, bool $json = false): string
    {
        return $this->text('inspect', $path, ...($json ? ['--json'] : []));
    }

    public function seal(string $input, ?string $output = null, bool $force = false,
                         ?string $passphrase = null, ?string $passphraseFile = null): string
    {
        return $this->crypt('seal', $input, $output, $force, $passphrase, $passphraseFile);
    }

    public function open(string $input, ?string $output = null, bool $force = false,
                         ?string $passphrase = null, ?string $passphraseFile = null): string
    {
        return $this->crypt('open', $input, $output, $force, $passphrase, $passphraseFile);
    }

    private function crypt(string $verb, string $input, ?string $output, bool $force,
                           ?string $passphrase, ?string $passphraseFile): string
    {
        $args = [$verb, $input];
        if ($output !== null) { $args[] = $output; }
        if ($force) { $args[] = '--force'; }
        $phrase = $passphrase ?? $this->passphrase;
        $pfile = $passphraseFile ?? $this->passphraseFile;
        [$out, $status] = $this->exec($args, $phrase, $pfile);
        if ($status !== 0) {
            throw new \RuntimeException($out !== '' ? $out : 'b4n1-enc refused the request');
        }
        return $out;
    }

    /** @param string ...$args */
    private function text(string ...$args): string
    {
        [$out, $_status] = $this->exec($args, null, null);
        return $out;
    }

    /**
     * Run the engine with the passphrase in the child's environment only.
     *
     * @param string[] $args
     * @return array{0: string, 1: int}
     */
    private function exec(array $args, ?string $passphrase, ?string $passphraseFile): array
    {
        $command = escapeshellarg($this->binary);
        foreach ($args as $arg) {
            $command .= ' ' . escapeshellarg($arg);
        }
        $prev = [];
        if ($passphrase !== null) {
            $prev['B4N1_ENC_PASSPHRASE'] = getenv('B4N1_ENC_PASSPHRASE');
            putenv('B4N1_ENC_PASSPHRASE=' . $passphrase);
        }
        if ($passphraseFile !== null) {
            $prev['B4N1_ENC_PASSPHRASE_FILE'] = getenv('B4N1_ENC_PASSPHRASE_FILE');
            putenv('B4N1_ENC_PASSPHRASE_FILE=' . $passphraseFile);
        }
        $output = [];
        $status = 0;
        exec($command . ' 2>&1', $output, $status);
        foreach ($prev as $key => $old) {
            putenv($old === false ? $key : $key . '=' . $old);
        }
        return [trim(implode("\n", $output)), $status];
    }
}
