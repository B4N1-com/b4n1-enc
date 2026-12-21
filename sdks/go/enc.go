// Package b4n1enc is the Go SDK for b4n1-enc: seal one file with a passphrase,
// open it anywhere.
//
// Every call is a thin spawn into the `b4n1-enc` binary resolved from the
// release asset (verified by SHA-256 and cached). No cryptographic logic lives
// here, so a fix in the engine reaches every language at once.
//
//	client, err := b4n1enc.New()
//	if err != nil { log.Fatal(err) }
//	fmt.Println(client.Version())
//
// The passphrase never travels in argv: it goes in the child's environment.
// Override the engine with B4N1_ENC_BIN (alias B4N1ENC_BIN_PATH).
package b4n1enc

import (
	"os"
	"os/exec"
	"strings"
)

// Version is the SDK version; it tracks the engine release.
const Version = "0.2.0"

// BinEnv is the environment variable that pins the engine binary.
const BinEnv = "B4N1_ENC_BIN"

// ErrNoEngine means the platform is not published and no override was given.
var ErrNoEngine = exec.ErrNotFound

// Binary resolves the engine path: the override wins, then the release asset.
func Binary() (string, error) {
	return resolveEngine()
}

// Client is a thin handle over the engine binary.
type Client struct {
	binary         string
	Passphrase     string
	PassphraseFile string
}

// New returns a client bound to the resolved engine.
func New() (*Client, error) {
	binary, err := Binary()
	if err != nil {
		return nil, err
	}
	return &Client{binary: binary}, nil
}

// CryptOptions controls seal and open. The passphrase goes in the child's
// environment, never in argv.
type CryptOptions struct {
	Force          bool
	Passphrase     string
	PassphraseFile string
}

func (c *Client) env(opts CryptOptions) []string {
	env := os.Environ()
	phrase := opts.Passphrase
	if phrase == "" {
		phrase = c.Passphrase
	}
	pfile := opts.PassphraseFile
	if pfile == "" {
		pfile = c.PassphraseFile
	}
	if phrase != "" {
		env = append(env, "B4N1_ENC_PASSPHRASE="+phrase)
	}
	if pfile != "" {
		env = append(env, "B4N1_ENC_PASSPHRASE_FILE="+pfile)
	}
	return env
}

func (c *Client) text(args ...string) (string, error) {
	cmd := exec.Command(c.binary, args...)
	out, err := cmd.CombinedOutput()
	return strings.TrimSpace(string(out)), err
}

func (c *Client) call(opts CryptOptions, args ...string) (string, error) {
	cmd := exec.Command(c.binary, args...)
	cmd.Env = c.env(opts)
	out, err := cmd.CombinedOutput()
	text := strings.TrimSpace(string(out))
	if err != nil {
		return text, &ResolveError{Code: "enc-refused", Msg: text}
	}
	return text, nil
}

// Version returns the engine version banner.
func (c *Client) Version() (string, error) { return c.text("--version") }

// Help returns the verb table.
func (c *Client) Help() (string, error) { return c.text("--help") }

// Licenses prints the full license text; it never asks for a key.
func (c *Client) Licenses() (string, error) { return c.text("licenses") }

// Demo runs the offline demonstration with numbers for this machine.
func (c *Client) Demo() (string, error) { return c.text("demo") }

// Docs returns the bundled manual, optionally one section.
func (c *Client) Docs(section string) (string, error) {
	if section == "" {
		return c.text("docs")
	}
	return c.text("docs", "--section", section)
}

// Inspect reads the header, KDF and frame count without a passphrase.
func (c *Client) Inspect(path string, json bool) (string, error) {
	args := []string{"inspect", path}
	if json {
		args = append(args, "--json")
	}
	return c.text(args...)
}

// Seal compresses (zstd) then encrypts one file. Empty output uses the default.
func (c *Client) Seal(input, output string, opts CryptOptions) (string, error) {
	args := []string{"seal", input}
	if output != "" {
		args = append(args, output)
	}
	if opts.Force {
		args = append(args, "--force")
	}
	return c.call(opts, args...)
}

// Open decrypts and decompresses one sealed file. Empty output uses the default.
func (c *Client) Open(input, output string, opts CryptOptions) (string, error) {
	args := []string{"open", input}
	if output != "" {
		args = append(args, output)
	}
	if opts.Force {
		args = append(args, "--force")
	}
	return c.call(opts, args...)
}
