package b4n1enc

import (
	"encoding/json"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

const testPass = "frase-de-prueba-larga-42"

func engineGuard(t *testing.T) {
	t.Helper()
	if os.Getenv(BinEnv) != "" {
		return
	}
	if _, err := resolveEngine(); err != nil {
		t.Skipf("no engine available (set %s): %v", BinEnv, err)
	}
}

func newClient(t *testing.T) *Client {
	t.Helper()
	engineGuard(t)
	client, err := New()
	if err != nil {
		t.Fatalf("engine should resolve: %v", err)
	}
	return client
}

func TestVersionMatchesEngine(t *testing.T) {
	out, err := newClient(t).Version()
	if err != nil {
		t.Fatalf("version: %v", err)
	}
	if !strings.Contains(out, "v"+Version) {
		t.Fatalf("engine banner %q does not mention the SDK version %q", out, Version)
	}
}

func TestSealOpenRoundTrip(t *testing.T) {
	client := newClient(t)
	dir := t.TempDir()
	src := filepath.Join(dir, "carta.txt")
	body := "linea uno\nlinea dos\n"
	if err := os.WriteFile(src, []byte(body), 0o600); err != nil {
		t.Fatal(err)
	}
	if _, err := client.Seal(src, "", CryptOptions{Passphrase: testPass}); err != nil {
		t.Fatalf("seal: %v", err)
	}
	sealed := src + ".b4n1enc"
	raw, err := os.ReadFile(sealed)
	if err != nil {
		t.Fatalf("sealed file missing: %v", err)
	}
	if strings.Contains(string(raw), "linea uno") {
		t.Fatal("plaintext is readable inside the sealed file")
	}
	out := filepath.Join(dir, "vuelta.txt")
	if _, err := client.Open(sealed, out, CryptOptions{Passphrase: testPass}); err != nil {
		t.Fatalf("open: %v", err)
	}
	back, err := os.ReadFile(out)
	if err != nil || string(back) != body {
		t.Fatalf("round trip differs: %q %v", back, err)
	}
}

func TestInspectReportsV2Zstd(t *testing.T) {
	client := newClient(t)
	dir := t.TempDir()
	src := filepath.Join(dir, "dato.txt")
	if err := os.WriteFile(src, []byte(strings.Repeat("la misma frase repetida ", 200)), 0o600); err != nil {
		t.Fatal(err)
	}
	if _, err := client.Seal(src, "", CryptOptions{Passphrase: testPass}); err != nil {
		t.Fatalf("seal: %v", err)
	}
	raw, err := client.Inspect(src+".b4n1enc", true)
	if err != nil {
		t.Fatalf("inspect: %v", err)
	}
	var info map[string]any
	if err := json.Unmarshal([]byte(raw), &info); err != nil {
		t.Fatalf("inspect json: %v (%q)", err, raw)
	}
	if info["magic"] != "B4N1ENC2" || info["compression"] != "zstd" {
		t.Fatalf("unexpected header: %v", info)
	}
}

func TestWrongPassphraseIsRefused(t *testing.T) {
	client := newClient(t)
	dir := t.TempDir()
	src := filepath.Join(dir, "secreto.txt")
	if err := os.WriteFile(src, []byte("contenido\n"), 0o600); err != nil {
		t.Fatal(err)
	}
	if _, err := client.Seal(src, "", CryptOptions{Passphrase: testPass}); err != nil {
		t.Fatalf("seal: %v", err)
	}
	_, err := client.Open(src+".b4n1enc", filepath.Join(dir, "mal.txt"),
		CryptOptions{Passphrase: "frase-equivocada-999"})
	if err == nil {
		t.Fatal("wrong passphrase was accepted")
	}
	if !strings.Contains(err.Error(), "wrong-passphrase") {
		t.Fatalf("missing typed code: %v", err)
	}
}

func TestDemoSucceedsOffline(t *testing.T) {
	out, err := newClient(t).Demo()
	if err != nil || !strings.Contains(out, "TODO OK") {
		t.Fatalf("demo failed: %q %v", out, err)
	}
}

func TestManualIsBundled(t *testing.T) {
	out, err := newClient(t).Docs("")
	if err != nil {
		t.Fatalf("docs: %v", err)
	}
	if !strings.Contains(strings.ToLower(out), "quickstart") {
		t.Fatalf("manual missing its quickstart section: %q", out)
	}
}

func TestLicensesNeedNoKey(t *testing.T) {
	out, err := newClient(t).Licenses()
	if err != nil || out == "" {
		t.Fatalf("licenses must print without a key: %v", err)
	}
}
