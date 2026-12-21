using System;
using System.Text.RegularExpressions;
using B4n1Enc;

namespace B4n1Enc.Tests
{
    /// <summary>
    /// Load test: the wrapper loads, publishes a semver and the engine answers.
    /// No test framework — a package reference would need a feed.
    /// </summary>
    internal static class Program
    {
        private static int _failures;

        private static int Main()
        {
            Check("SDK version is semver", Regex.IsMatch(EncClient.SdkVersion, @"^\d+\.\d+\.\d+$"),
                EncClient.SdkVersion);

            var binary = EncClient.ResolveBinary();
            if (binary == null)
            {
                Console.WriteLine("  ok   no engine resolved for this platform (B4N1_ENC_BIN unset)");
            }
            else
            {
                var version = new EncClient(binary).Version();
                Check("engine answers --version", version.Contains("b4n1-enc"), version);
            }

            Console.WriteLine(_failures == 0 ? "csharp sdk: PASS" : "csharp sdk: " + _failures + " FAILED");
            return _failures == 0 ? 0 : 1;
        }

        private static void Check(string label, bool ok, string detail = "")
        {
            if (ok)
            {
                Console.WriteLine("  ok   " + label);
                return;
            }

            _failures++;
            Console.WriteLine("  FAIL " + label + (detail.Length == 0 ? "" : " — " + detail));
        }
    }
}
