using B4n1Enc;

var client = new EncClient();
var version = client.Version();
if (string.IsNullOrWhiteSpace(version))
{
    throw new System.Exception("the installed engine answered an empty version");
}
System.Console.WriteLine("ok");
