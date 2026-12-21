import com.b4n1.enc.EncClient;

/** b4n1-enc: ask the engine its version and run the offline demo. No network. */
public final class Example {
    public static void main(String[] args) throws Exception {
        EncClient client = new EncClient();

        String version = client.version().trim();
        if (version.isEmpty()) {
            throw new IllegalStateException("the engine did not report a version");
        }

        String demo = client.demo().trim();
        if (demo.isEmpty()) {
            throw new IllegalStateException("the offline demo returned nothing");
        }

        String[] words = version.split("\\s+");
        System.out.println("b4n1-enc SDK " + EncClient.SDK_VERSION + " engine " + words[words.length - 1]);
    }
}
