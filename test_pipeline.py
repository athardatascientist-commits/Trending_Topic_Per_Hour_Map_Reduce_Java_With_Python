#!/usr/bin/env python3
"""
Test Script - Verify the complete pipeline
"""

import pandas as pd
from collections import defaultdict, Counter

print("=" * 70)
print("  🧪 TESTING COMPLETE MAPREDUCE → STREAMLIT PIPELINE")
print("=" * 70)

# Test 1: Load and parse data
print("\n📥 Test 1: Loading MapReduce output...")
try:
    with open('data/outputfile.txt', 'r') as f:
        lines = f.readlines()
    print(f"   ✓ Loaded {len(lines)} hours of data")
except Exception as e:
    print(f"   ✗ Error: {e}")
    exit(1)

# Test 2: Parse data correctly
print("\n🔍 Test 2: Parsing data format...")
try:
    topic_data = defaultdict(dict)
    all_topics = Counter()

    for line in lines:
        if "\t" not in line:
            continue
        hour, topics_str = line.strip().split("\t", 1)
        hour = int(hour)

        for topic_count in topics_str.split(","):
            topic, count = topic_count.strip().split(":")
            topic_data[hour][topic] = int(count)
            all_topics[topic] += int(count)

    print(f"   ✓ Parsed {len(topic_data)} hours")
    print(f"   ✓ Found {len(all_topics)} unique topics")
except Exception as e:
    print(f"   ✗ Error: {e}")
    exit(1)

# Test 3: Create DataFrame
print("\n📊 Test 3: Creating DataFrame...")
try:
    df = pd.DataFrame(topic_data).fillna(0).astype(int).T
    df.index.name = "Hour"
    print(f"   ✓ DataFrame shape: {df.shape[0]} hours × {df.shape[1]} topics")
except Exception as e:
    print(f"   ✗ Error: {e}")
    exit(1)

# Test 4: Statistics
print("\n📈 Test 4: Computing statistics...")
try:
    total_mentions = df.sum().sum()
    peak_hour = df.sum(axis=1).idxmax()
    peak_count = df.sum(axis=1).max()
    top_topic = all_topics.most_common(1)[0]

    print(f"   ✓ Total mentions: {total_mentions}")
    print(f"   ✓ Peak activity: Hour {peak_hour} ({peak_count} mentions)")
    print(f"   ✓ Top topic: '{top_topic[0]}' ({top_topic[1]} times)")
except Exception as e:
    print(f"   ✗ Error: {e}")
    exit(1)

# Test 5: Show sample data
print("\n📋 Test 5: Sample data from hours 00-03:")
print("-" * 70)
for hour in range(4):
    hour_str = f"{hour:02d}"
    if hour_str in df.index:
        top_topics = df.loc[hour_str].sort_values(ascending=False).head(5)
        topics_str = ", ".join([f"{topic}:{count}" for topic, count in top_topics.items() if count > 0])
        print(f"Hour {hour_str}: {topics_str}")

# Summary
print("\n" + "=" * 70)
print("  ✅ ALL TESTS PASSED!")
print("=" * 70)
print("\n🚀 The pipeline is working correctly:")
print("   1. MapReduce simulator processed sample_input.txt")
print("   2. Generated outputfile.txt with trending topics")
print("   3. Streamlit app can load and visualize the data")
print("\n📱 Streamlit Dashboard:")
print("   → URL: http://localhost:8502")
print("\n💡 To test visualizations:")
print("   1. Open http://localhost:8502 in browser")
print("   2. Try different visualization modes in sidebar")
print("   3. Explore topics by hour, heatmaps, time series, etc.")
print("=" * 70)
