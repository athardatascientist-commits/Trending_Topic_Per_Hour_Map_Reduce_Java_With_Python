# 🚀 Quick Start Guide

Welcome to the **Twitter Trending Topics Analytics** project!

## 🎯 3 Ways to Get Started

### 1️⃣ Python Simulator (Fastest)

```bash
python3 mapreduce_simulator.py
streamlit run app.py --server.port 8502
```

**Opens:** http://localhost:8502

✅ No setup required - works immediately

---

### 2️⃣ Docker (Recommended)

```bash
docker compose up --build
```

**Opens:** http://localhost:8501

✅ Zero configuration, production-ready

---

### 3️⃣ Java MapReduce (Full Implementation)

```bash
./run_java_mapreduce.sh
streamlit run app.py --server.port 8502
```

**Opens:** http://localhost:8502

✅ Real Hadoop MapReduce, complete pipeline

---

## 📊 What You'll See

An interactive dashboard with 6 visualization modes:

1. **Overview Dashboard** - Key metrics
2. **Top Topics by Hour** - Hour selection
3. **Most Frequent Topics** - Leaderboards
4. **Hourly Trends Heatmap** - Visual patterns
5. **Time Series Analysis** - Topic tracking
6. **Topic Distribution** - Pie charts

---

## 📁 Project Structure

```
BDAAssignment/
├── app.py                      # Streamlit dashboard
├── mapreduce_simulator.py      # Python MapReduce
├── test_pipeline.py            # Test script
├── requirements.txt            # Dependencies
├── Dockerfile                  # Docker config
├── docker-compose.yml          # Docker setup
│
├── src/                        # Java MapReduce
│   ├── TwitterMapper.java
│   ├── TwitterReducer.java
│   └── TwitterDriver.java
│
├── StandaloneMapper.java       # Java standalone
├── StandaloneReducer.java      # Java standalone
├── run_java_mapreduce.sh       # Run Java
│
├── data/                       # Data files
│   ├── sample_input.txt        # Sample data
│   └── outputfile.txt          # MapReduce output
│
└── docs/                       # Documentation
    ├── QUICKSTART.md           # This file
    └── Report_M_Athar_221980010.pdf
```

---

## 🗺️ Pipeline Overview

```
Twitter Data → MapReduce → Output File → Streamlit Dashboard
  (hour,    → (tokenize) → (hour, topic  → (interactive
   text)       filter)      counts)       charts)
              count
```

---

## 📚 Full Documentation

For complete documentation, see:
**[README.md](../README.md)** - Full project guide

Includes:
- Detailed installation instructions
- Java MapReduce implementation details
- Python simulator documentation
- Docker deployment guide
- Custom data usage
- Troubleshooting
- And more!

---

## 🧪 Testing

Verify everything works:

```bash
python3 test_pipeline.py
```

Expected output:
```
✓ Loaded 24 hours of data
✓ Parsed 24 hours
✓ Found 80+ unique topics
✓ Streamlit app is running
```

---

## 🔄 Using Your Own Data

### Format

Create a file with format:
```
hour\t tweet_text
00	This is a tweet for hour 0
01	Another tweet for hour 1
```

### Process

**Python:**
```bash
# Edit mapreduce_simulator.py line 102
input_file = 'data/my_data.txt'
python3 mapreduce_simulator.py
```

**Java:**
```bash
cp my_data.txt data/sample_input.txt
./run_java_mapreduce.sh
```

---

## 🐛 Common Issues

### Port in Use
```bash
streamlit run app.py --server.port 8503
```

### No Docker
```bash
# Use Python instead
python3 mapreduce_simulator.py
streamlit run app.py --server.port 8502
```

### No Java
```bash
# Use Python simulator
python3 mapreduce_simulator.py
```

### Data Missing
```bash
# Regenerate
python3 mapreduce_simulator.py
# OR
./run_java_mapreduce.sh
```

---

## 💡 Tips

- **Quick Test**: `python3 test_pipeline.py`
- **View Data**: `cat data/outputfile.txt`
- **Different Port**: `--server.port <number>`
- **Check Docs**: See `README.md`
- **Need Help**: Check troubleshooting in README

---

## 🎉 Get Started Now!

```bash
# Choose one:

# Python (easiest)
python3 mapreduce_simulator.py && streamlit run app.py --server.port 8502

# Docker (production)
docker compose up --build

# Java (learning)
./run_java_mapreduce.sh && streamlit run app.py --server.port 8502

# Then open http://localhost:8501 or 8502
```

**Happy Analyzing!** 📊✨

---

*For complete documentation, see [README.md](../README.md)*
