import com.b4n1.enc.EncClient;

import java.nio.file.Files;
import java.nio.file.Path;

/** Offline smoke test: no network, no install, just the resolved engine. */
public final class Smoke {

    private static final String PASS = "frase-de-prueba-larga-42";
    private static int failed = 0;

    public static void main(String[] args) throws Exception {
        check("engine resolves for this platform", () -> {
            if (EncClient.resolveBinary() == null) {
                throw new AssertionError("no engine resolved and no B4N1_ENC_BIN");
            }
        });

        Path dir = Files.createTempDirectory("b4n1-enc-java-");
        Path src = dir.resolve("carta.txt");
        Files.writeString(src, "linea uno\nlinea dos\n");
        Path sealed = dir.resolve("carta.txt.b4n1enc");
        EncClient client = new EncClient(null, PASS, null);

        check("reports the SDK version", () -> {
            if (!EncClient.SDK_VERSION.matches("\\d+\\.\\d+\\.\\d+")) {
                throw new AssertionError("wrong SDK version");
            }
        });
        check("version matches the engine", () -> expect(client.version(), "v" + EncClient.SDK_VERSION));
        check("seal and open round trip", () -> {
            try {
                client.seal(src.toString(), null, false, null, null);
                if (!Files.exists(sealed)) {
                    throw new AssertionError("no sealed file");
                }
                String raw = new String(Files.readAllBytes(sealed),
                        java.nio.charset.StandardCharsets.ISO_8859_1);
                if (raw.contains("linea uno")) {
                    throw new AssertionError("plaintext readable");
                }
                Path out = dir.resolve("vuelta.txt");
                client.open(sealed.toString(), out.toString(), false, null, null);
                if (!Files.readString(out).equals("linea uno\nlinea dos\n")) {
                    throw new AssertionError("round trip differs");
                }
            } catch (java.io.IOException e) {
                throw new AssertionError(e.getMessage());
            }
        });
        check("inspect reports the v2 zstd header", () -> {
            String info = client.inspect(sealed.toString(), true);
            if (!info.contains("\"magic\":\"B4N1ENC2\"")
                    || !info.contains("\"compression\":\"zstd\"")) {
                throw new AssertionError(info);
            }
        });
        check("wrong passphrase is refused", () -> {
            EncClient bad = new EncClient(null, "frase-equivocada-999", null);
            try {
                bad.open(sealed.toString(), dir.resolve("mal.txt").toString(), false, null, null);
                throw new AssertionError("wrong passphrase was accepted");
            } catch (IllegalStateException e) {
                if (!e.getMessage().contains("wrong-passphrase")) {
                    throw new AssertionError("missing typed code: " + e.getMessage());
                }
            }
        });
        check("demo succeeds offline", () -> expect(client.demo(), "TODO OK"));
        check("manual is served from inside the binary", () -> expect(client.docs(null).toLowerCase(), "quickstart"));
        check("licenses print without any key", () -> {
            if (client.licenses().isEmpty()) {
                throw new AssertionError("empty licenses");
            }
        });

        System.out.println();
        System.out.println(failed == 0 ? "java SDK: all checks passed" : "java SDK: " + failed + " failed");
        if (failed != 0) {
            System.exit(1);
        }
    }

    private static void expect(String output, String needle) {
        if (!output.toLowerCase().contains(needle.toLowerCase())) {
            throw new AssertionError("expected '" + needle + "' in: " + output);
        }
    }

    private static void check(String name, Runnable probe) {
        try {
            probe.run();
            System.out.println("  \u2713 " + name);
        } catch (RuntimeException | AssertionError error) {
            failed++;
            System.out.println("  \u2717 " + name + ": " + error.getMessage());
        }
    }
}
