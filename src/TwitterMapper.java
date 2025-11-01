import java.io.IOException;
import java.util.*;

import org.apache.hadoop.io.*;
import org.apache.hadoop.mapreduce.Mapper;

public class TopicMapper extends Mapper<LongWritable, Text, Text, Text> {

    private static final Set<String> STOPWORDS = new HashSet<String>(Arrays.asList(
        "the", "and", "is", "to", "of", "in", "for", "our", "on", "a", "an", "with",
        "at", "by", "this", "that", "from", "you", "your", "are", "has", "have", "it",
        "was", "as", "be", "but", "if", "we", "us"
    ));

    @Override
    protected void map(LongWritable key, Text value, Context context)
            throws IOException, InterruptedException {
        try {
            String[] parts = value.toString().split("\t", 2);
            if (parts.length < 2) return;

            String hour = parts[0].trim();
            String tweet = parts[1].toLowerCase()
                                   .replaceAll("https?://\\S+", "")    // remove URLs
                                   .replaceAll("[^a-z0-9#@\\s]", "")   // remove special chars
                                   .trim();

            for (String token : tweet.split("\\s+")) {
                if (token.length() < 3 || STOPWORDS.contains(token)) continue;
                context.write(new Text(hour), new Text(token));
            }
        } catch (Exception e) {
            // Skip malformed lines
        }
    }
}
