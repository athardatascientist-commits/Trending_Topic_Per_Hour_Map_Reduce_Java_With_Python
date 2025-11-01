import java.io.IOException;
import java.util.*;

import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.Reducer;

public class TopicReducer extends Reducer<Text, Text, Text, Text> {

    private static final int TOP_N = 5;

    @Override
    protected void reduce(Text hour, Iterable<Text> values, Context context)
            throws IOException, InterruptedException {

        Map<String, Integer> topicCounts = new HashMap<String, Integer>();

        for (Text val : values) {
            String word = val.toString();
            Integer count = topicCounts.get(word);
            topicCounts.put(word, (count == null) ? 1 : count + 1);
        }

        if (topicCounts.isEmpty()) {
            context.write(hour, new Text("No trending topics"));
            return;
        }

        List<Map.Entry<String, Integer>> sorted = new ArrayList<Map.Entry<String, Integer>>(topicCounts.entrySet());

        Collections.sort(sorted, new Comparator<Map.Entry<String, Integer>>() {
            public int compare(Map.Entry<String, Integer> e1, Map.Entry<String, Integer> e2) {
                return e2.getValue().compareTo(e1.getValue()); // Descending
            }
        });

        List<String> topTopics = new ArrayList<String>();
        for (int i = 0; i < Math.min(TOP_N, sorted.size()); i++) {
            Map.Entry<String, Integer> entry = sorted.get(i);
            topTopics.add(entry.getKey() + ":" + entry.getValue());
        }

        context.write(hour, new Text(join(topTopics, ", ")));
    }

    private String join(List<String> items, String delimiter) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < items.size(); i++) {
            sb.append(items.get(i));
            if (i < items.size() - 1) sb.append(delimiter);
        }
        return sb.toString();
    }
}

