#!/usr/bin/env python3
"""
MapReduce Simulator
Simulates the Hadoop MapReduce process from TwitterMapper.java and TwitterReducer.java
"""

import sys
from collections import defaultdict, Counter
import re

# Stop words from TwitterMapper.java
STOPWORDS = {
    "the", "and", "is", "to", "of", "in", "for", "our", "on", "a", "an", "with",
    "at", "by", "this", "that", "from", "you", "your", "are", "has", "have", "it",
    "was", "as", "be", "but", "if", "we", "us"
}

def map_phase(input_file):
    """
    Simulates the Map phase - similar to TwitterMapper
    Input: hour\t tweet_text
    Output: (hour, word) pairs
    """
    mapped_data = defaultdict(list)

    with open(input_file, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if '\t' not in line:
                continue

            try:
                hour, tweet = line.split('\t', 1)
                hour = hour.strip()

                # Clean the tweet - same logic as TwitterMapper
                tweet = tweet.lower()
                tweet = re.sub(r'https?://\S+', '', tweet)  # Remove URLs
                tweet = re.sub(r'[^a-z0-9#@\s]', '', tweet)  # Remove special chars
                tweet = tweet.strip()

                # Tokenize and filter
                for token in tweet.split():
                    if len(token) < 3 or token in STOPWORDS:
                        continue
                    mapped_data[hour].append(token)

            except Exception as e:
                print(f"Warning: Skipping malformed line: {line[:50]}", file=sys.stderr)

    return mapped_data

def shuffle_sort(mapped_data):
    """
    Simulates the Shuffle & Sort phase
    Groups tokens by hour
    """
    grouped = defaultdict(list)
    for hour, tokens in mapped_data.items():
        grouped[hour].extend(tokens)
    return grouped

def reduce_phase(grouped_data):
    """
    Simulates the Reduce phase - similar to TwitterReducer
    Counts and finds top 5 topics per hour
    """
    reduced_output = {}

    for hour, tokens in grouped_data.items():
        # Count occurrences
        topic_counts = Counter(tokens)

        # Get top 5 topics (sorted by count, descending)
        top_topics = topic_counts.most_common(5)

        # Format as "topic:count, topic:count, ..."
        formatted_topics = [f"{topic}:{count}" for topic, count in top_topics]
        reduced_output[hour] = ", ".join(formatted_topics)

    return reduced_output

def write_output(reduced_data, output_file):
    """Write the final output in the same format as MapReduce"""
    with open(output_file, 'w', encoding='utf-8') as f:
        # Sort by hour (numerical order)
        for hour in sorted(reduced_data.keys(), key=lambda x: int(x)):
            f.write(f"{hour}\t{reduced_data[hour]}\n")

def main():
    input_file = 'data/sample_input.txt'
    output_file = 'data/outputfile.txt'

    print("🗺️  MAP PHASE: Extracting tokens from tweets...")
    mapped_data = map_phase(input_file)
    print(f"   ✓ Processed {len(mapped_data)} hours")

    print("\n🔀 SHUFFLE & SORT PHASE: Grouping tokens by hour...")
    grouped_data = shuffle_sort(mapped_data)
    total_tokens = sum(len(tokens) for tokens in grouped_data.values())
    print(f"   ✓ Grouped {total_tokens} tokens")

    print("\n⬇️  REDUCE PHASE: Counting and finding top topics...")
    reduced_data = reduce_phase(grouped_data)
    print(f"   ✓ Generated output for {len(reduced_data)} hours")

    print(f"\n💾 Writing output to {output_file}...")
    write_output(reduced_data, output_file)
    print("   ✓ Complete!\n")

    # Display sample output
    print("📊 SAMPLE OUTPUT:")
    print("-" * 60)
    with open(output_file, 'r') as f:
        for i, line in enumerate(f):
            if i < 5:  # Show first 5 lines
                print(line.rstrip())
            elif i == 5:
                print("   ...")
                break
    print("-" * 60)

    print("\n✅ MapReduce simulation complete!")
    print(f"   Input:  {input_file}")
    print(f"   Output: {output_file}")
    print(f"\n🚀 Now you can run: streamlit run app.py")

if __name__ == '__main__':
    main()
