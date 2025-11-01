import java.io.*;
import java.util.*;

public class StandaloneReducer {
    private static final int TOP_N = 5;

    public static void main(String[] args) throws Exception {
        if (args.length < 2) {
            System.err.println("Usage: StandaloneReducer <input_file> <output_file>");
            System.exit(1);
        }

        String inputFile = args[0];
        String outputFile = args[1];

        Map<String, Map<String, Integer>> hourTopicCounts = new HashMap<>();
        BufferedReader reader = new BufferedReader(new FileReader(inputFile));
        String line;

        while ((line = reader.readLine()) != null) {
            if (!line.contains("\t")) continue;

            String[] parts = line.split("\t", 2);
            String hour = parts[0].trim();
            String tokensStr = parts[1].trim();

            Map<String, Integer> topicCounts = hourTopicCounts.getOrDefault(hour, new HashMap<>());

            for (String token : tokensStr.split(",")) {
                token = token.trim();
                if (!token.isEmpty()) {
                    topicCounts.put(token, topicCounts.getOrDefault(token, 0) + 1);
                }
            }

            hourTopicCounts.put(hour, topicCounts);
        }
        reader.close();

        // Sort and get top N topics for each hour
        PrintWriter writer = new PrintWriter(new FileWriter(outputFile));
        List<String> sortedHours = new ArrayList<>(hourTopicCounts.keySet());
        Collections.sort(sortedHours, Comparator.comparingInt(Integer::parseInt));

        for (String hour : sortedHours) {
            Map<String, Integer> topicCounts = hourTopicCounts.get(hour);

            List<Map.Entry<String, Integer>> sorted = new ArrayList<>(topicCounts.entrySet());
            Collections.sort(sorted, (e1, e2) -> e2.getValue().compareTo(e1.getValue()));

            writer.print(hour + "\t");
            for (int i = 0; i < Math.min(TOP_N, sorted.size()); i++) {
                Map.Entry<String, Integer> entry = sorted.get(i);
                if (i > 0) writer.print(", ");
                writer.print(entry.getKey() + ":" + entry.getValue());
            }
            writer.println();
        }
        writer.close();

        System.out.println("✓ Reduce phase complete: " + sortedHours.size() + " hours processed");
    }
}
