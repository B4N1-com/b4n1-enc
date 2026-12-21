using System;
using System.IO;
using System.Text;
using B4n1Enc;

// Offline smoke test: no network, no install, just the resolved engine.

var failures = 0;

void Check(string name, Action probe)
{
    try
    {
        probe();
        Console.WriteLine($"  \u2713 {name}");
    }
    catch (Exception error)
    {
        failures++;
        Console.WriteLine($"  \u2713 {name}: {error.Message}".Replace('\u2713', '\u2717'));
    }
}

void Assert(bool condition, string message)
{
    if (!condition)
    {
        throw new InvalidOperationException(message);
    }
}

const string Pass = "frase-de-prueba-larga-42";

Check("engine resolves for this platform", () =>
    Assert(EncClient.ResolveBinary() != null, "no engine resolved and no B4N1_ENC_BIN"));

var dir = Path.Combine(Path.GetTempPath(), "b4n1-enc-cs-" + Environment.ProcessId);
Directory.CreateDirectory(dir);
var src = Path.Combine(dir, "carta.txt");
File.WriteAllText(src, "linea uno\nlinea dos\n");
var sealedPath = src + ".b4n1enc";
var client = new EncClient(null, Pass);

Check("reports the SDK version", () =>
    Assert(System.Text.RegularExpressions.Regex.IsMatch(EncClient.SdkVersion, @"^\d+\.\d+\.\d+$"),
        "wrong version"));

Check("version matches the engine", () =>
    Assert(client.Version().Contains("v" + EncClient.SdkVersion), client.Version()));

Check("seal and open round trip", () =>
{
    client.Seal(src);
    Assert(File.Exists(sealedPath), "no sealed file");
    var raw = Encoding.Latin1.GetString(File.ReadAllBytes(sealedPath));
    Assert(!raw.Contains("linea uno"), "plaintext readable");
    var outPath = Path.Combine(dir, "vuelta.txt");
    client.Open(sealedPath, outPath);
    Assert(File.ReadAllText(outPath) == "linea uno\nlinea dos\n", "round trip differs");
});

Check("inspect reports the v2 zstd header", () =>
{
    var info = client.Inspect(sealedPath, true);
    Assert(info.Contains("\"magic\":\"B4N1ENC2\"") && info.Contains("\"compression\":\"zstd\""), info);
});

Check("wrong passphrase is refused", () =>
{
    var bad = new EncClient(null, "frase-equivocada-999");
    var threw = false;
    try
    {
        bad.Open(sealedPath, Path.Combine(dir, "mal.txt"));
    }
    catch (InvalidOperationException error)
    {
        threw = error.Message.Contains("wrong-passphrase");
    }
    Assert(threw, "wrong passphrase was accepted");
});

Check("demo succeeds offline", () => Assert(client.Demo().Contains("TODO OK"), "demo failed"));
Check("manual is served from inside the binary", () =>
    Assert(client.Docs().ToLowerInvariant().Contains("quickstart"), "no sections"));
Check("licenses print without any key", () => Assert(client.Licenses().Length > 0, "empty licenses"));

Directory.Delete(dir, true);

Console.WriteLine();
Console.WriteLine(failures == 0 ? "csharp SDK: all checks passed" : $"csharp SDK: {failures} failed");
return failures == 0 ? 0 : 1;
