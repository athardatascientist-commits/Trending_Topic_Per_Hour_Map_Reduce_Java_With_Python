import java.io.*;
import java.util.*;

public class StandaloneMapper {
    private static final Set<String> STOPWORDS = new HashSet<String>(Arrays.asList(
        "the", "and", "is", "to", "of", "in", "for", "our", "on", "a", "an", "with",
        "at", "by", "this", "that", "from", "you", "your", "are", "has", "have", "it",
        "was", "as", "be", "but", "if", "we", "us"
    ));

    public static void main(String[] args) throws Exception {
        if (args.length < 2) {
            System.err.println("Usage: StandaloneMapper <input_file> <output_file>");
            System.exit(1);
        }

        String inputFile = args[0];
        String outputFile = args[1];

        Map<String, List<String>> mappedData = new HashMap<>();
        BufferedReader reader = new BufferedReader(new FileReader(inputFile));
        String line;

        while ((line = reader.readLine()) != null) {
            if (!line.contains("\t")) continue;

            String[] parts = line.split("\t", 2);
            String hour = parts[0].trim();
            String tweet = parts[1].toLowerCase()
                                .replaceAll("https?://\\S+", "")
                                .replaceAll("[^a-z0-9#@\\s]", "")
                                .trim();

            List<String> tokens = mappedData.getOrDefault(hour, new ArrayList<>());

            for (String token : tweet.split("\\s+")) {
                if (token.length() < 3 || STOPWORDS.contains(token)) continue;
                tokens.add(token);
            }

            mappedData.put(hour, tokens);
        }
        reader.close();

        // Write mapped output
        PrintWriter writer = new PrintWriter(new FileWriter(outputFile));
        for (Map.Entry<String, List<String>> entry : mappedData.entrySet()) {
            writer.print(entry.getKey() + "\t");
            for (int i = 0; i < entry.getValue().size(); i++) {
                if (i > 0) writer.print(",");
                writer.print(entry.getValue().get(i));
            }
            writer.println();
        }
        writer.close();

        System.out.println("✓ Map phase complete: " + mappedData.size() + " hours processed");
    }
}
