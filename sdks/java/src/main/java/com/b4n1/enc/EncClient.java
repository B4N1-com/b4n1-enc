package com.b4n1.enc;

import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

/**
 * b4n1-enc SDK — seal one file with a passphrase, open it anywhere, Java wrapper.
 *
 * <p>Every call is a thin spawn into the {@code b4n1-enc} binary resolved from
 * the release asset (verified by SHA-256 and cached). No cryptographic logic
 * lives here, so a fix in the engine reaches every language at once.
 *
 * <pre>{@code
 * EncClient client = new EncClient(null, "a long phrase you will not forget");
 * client.seal("informe.pdf", null, false, null, null);
 * }</pre>
 *
 * <p>The passphrase never travels in argv: it goes in the child's environment.
 * Override the engine with {@code B4N1_ENC_BIN} (alias {@code B4N1ENC_BIN_PATH}).
 */
public final class EncClient {

    /** SDK version; it tracks the engine release. */
    public static final String SDK_VERSION = "0.2.0";

    private final String binary;
    private final String passphrase;
    private final String passphraseFile;

    public EncClient() {
        this(null, null, null);
    }

    public EncClient(String binaryPath) {
        this(binaryPath, null, null);
    }

    public EncClient(String binaryPath, String passphrase, String passphraseFile) {
        String resolved = binaryPath != null ? binaryPath : resolveBinary();
        if (resolved == null) {
            throw new IllegalStateException("b4n1-enc engine not found. Set B4N1_ENC_BIN.");
        }
        this.binary = resolved;
        this.passphrase = passphrase;
        this.passphraseFile = passphraseFile;
    }

    /** Absolute path of the engine. Throws a typed failure when none resolves. */
    public static String resolveBinary() {
        return Resolver.resolve();
    }

    public String version() { return text("--version"); }
    public String help() { return text("--help"); }
    public String licenses() { return text("licenses"); }
    public String demo() { return text("demo"); }

    public String docs(String section) {
        return section == null ? text("docs") : text("docs", "--section", section);
    }

    public String inspect(String path, boolean json) {
        return json ? text("inspect", path, "--json") : text("inspect", path);
    }

    public String seal(String input, String output, boolean force,
                       String passphrase, String passphraseFile) {
        return crypt("seal", input, output, force, passphrase, passphraseFile);
    }

    public String open(String input, String output, boolean force,
                       String passphrase, String passphraseFile) {
        return crypt("open", input, output, force, passphrase, passphraseFile);
    }

    private String crypt(String verb, String input, String output, boolean force,
                         String passphrase, String passphraseFile) {
        List<String> args = new ArrayList<>();
        args.add(verb);
        args.add(input);
        if (output != null) {
            args.add(output);
        }
        if (force) {
            args.add("--force");
        }
        String phrase = passphrase != null ? passphrase : this.passphrase;
        String pfile = passphraseFile != null ? passphraseFile : this.passphraseFile;
        Outcome out = exec(args, phrase, pfile);
        if (out.status != 0) {
            throw new IllegalStateException(
                    out.text.isEmpty() ? "b4n1-enc refused the request" : out.text);
        }
        return out.text;
    }

    private String text(String... args) {
        return exec(Arrays.asList(args), null, null).text;
    }

    private Outcome exec(List<String> args, String phrase, String pfile) {
        List<String> command = new ArrayList<>();
        command.add(binary);
        command.addAll(args);
        ProcessBuilder pb = new ProcessBuilder(command).redirectErrorStream(true);
        if (phrase != null) {
            pb.environment().put("B4N1_ENC_PASSPHRASE", phrase);
        }
        if (pfile != null) {
            pb.environment().put("B4N1_ENC_PASSPHRASE_FILE", pfile);
        }
        try {
            Process process = pb.start();
            String output = new String(process.getInputStream().readAllBytes(),
                    StandardCharsets.UTF_8);
            int status = process.waitFor();
            return new Outcome(output.trim(), status);
        } catch (java.io.IOException | InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException("b4n1-enc engine call failed", error);
        }
    }

    private static final class Outcome {
        final String text;
        final int status;

        Outcome(String text, int status) {
            this.text = text;
            this.status = status;
        }
    }
}
