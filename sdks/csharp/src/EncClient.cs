using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;

namespace B4n1Enc;

/// <summary>
/// b4n1-enc SDK — seal one file with a passphrase, open it anywhere, .NET wrapper.
///
/// Every call is a thin spawn into the <c>b4n1-enc</c> binary resolved from the
/// release asset (verified by SHA-256 and cached). No cryptographic logic lives
/// here, so a fix in the engine reaches every language at once.
///
/// The passphrase never travels in argv: it goes in the child's environment.
/// Override the engine with <c>B4N1_ENC_BIN</c> (alias <c>B4N1ENC_BIN_PATH</c>).
/// </summary>
public sealed class EncClient
{
    /// <summary>SDK version; it tracks the engine release.</summary>
    public const string SdkVersion = "0.2.0";

    private readonly string _binary;
    private readonly string? _passphrase;
    private readonly string? _passphraseFile;

    public EncClient(string? binaryPath = null, string? passphrase = null,
        string? passphraseFile = null)
    {
        _binary = binaryPath ?? ResolveBinary()
            ?? throw new InvalidOperationException(
                "b4n1-enc engine not found. Set B4N1_ENC_BIN.");
        _passphrase = passphrase;
        _passphraseFile = passphraseFile;
    }

    /// <summary>Absolute path of the engine, or throws a typed resolver failure.</summary>
    public static string? ResolveBinary() => Resolver.Resolve();

    public string Version() => Text("--version");

    public string Help() => Text("--help");

    public string Licenses() => Text("licenses");

    public string Demo() => Text("demo");

    public string Docs(string? section = null) =>
        section == null ? Text("docs") : Text("docs", "--section", section);

    public string Inspect(string path, bool json = false) =>
        Text(WithFlag(new[] { "inspect", path }, "--json", json));

    public string Seal(string input, string? output = null, bool force = false,
        string? passphrase = null, string? passphraseFile = null) =>
        Crypt("seal", input, output, force, passphrase, passphraseFile);

    public string Open(string input, string? output = null, bool force = false,
        string? passphrase = null, string? passphraseFile = null) =>
        Crypt("open", input, output, force, passphrase, passphraseFile);

    private string Crypt(string verb, string input, string? output, bool force,
        string? passphrase, string? passphraseFile)
    {
        var args = new List<string> { verb, input };
        if (output != null)
        {
            args.Add(output);
        }
        if (force)
        {
            args.Add("--force");
        }
        var (outputText, status) = Run(args.ToArray(),
            passphrase ?? _passphrase, passphraseFile ?? _passphraseFile);
        if (status != 0)
        {
            throw new InvalidOperationException(
                outputText.Length > 0 ? outputText : "b4n1-enc refused the request");
        }
        return outputText;
    }

    private static string[] WithFlag(string[] baseArgs, string flag, bool on)
    {
        if (!on)
        {
            return baseArgs;
        }
        var args = new List<string>(baseArgs) { flag };
        return args.ToArray();
    }

    private string Text(params string[] args) => Run(args, null, null).Output;

    private (string Output, int Status) Run(string[] args, string? passphrase,
        string? passphraseFile)
    {
        var start = new ProcessStartInfo(_binary)
        {
            RedirectStandardOutput = true,
            RedirectStandardError = true,
            UseShellExecute = false,
        };
        foreach (var arg in args)
        {
            start.ArgumentList.Add(arg);
        }
        if (passphrase != null)
        {
            start.Environment["B4N1_ENC_PASSPHRASE"] = passphrase;
        }
        if (passphraseFile != null)
        {
            start.Environment["B4N1_ENC_PASSPHRASE_FILE"] = passphraseFile;
        }

        using var process = Process.Start(start)
            ?? throw new InvalidOperationException("could not start the b4n1-enc engine");
        var output = process.StandardOutput.ReadToEnd();
        var error = process.StandardError.ReadToEnd();
        process.WaitForExit();
        var text = (output.Length > 0 ? output : error).Trim();
        return (text, process.ExitCode);
    }
}
