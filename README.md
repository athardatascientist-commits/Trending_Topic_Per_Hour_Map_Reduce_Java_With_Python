# 🐦 Twitter Trending Topics Analytics

Interactive data visualization dashboard built with **Streamlit** that displays trending topics analyzed using **Hadoop MapReduce**. Complete Big Data pipeline from processing to visualization.

![Dashboard](https://via.placeholder.com/800x400?text=Interactive+Dashboard)

## 🚀 Quick Start (3 Options)

### 1️⃣ Python Simulator (Fastest)

```bash
python3 mapreduce_simulator.py
streamlit run app.py --server.port 8502
```

**→ Opens: http://localhost:8502**

### 2️⃣ Docker (Production)

```bash
docker compose up --build
```

**→ Opens: http://localhost:8501**

### 3️⃣ Java MapReduce (Full Implementation)

```bash
./run_java_mapreduce.sh
streamlit run app.py --server.port 8502
```

**→ Opens: http://localhost:8502**

---

## 📊 Dashboard Features

### 6 Interactive Visualizations:

1. **📈 Overview Dashboard** - Key metrics & statistics
2. **🔍 Top Topics by Hour** - Select any hour (0-23)
3. **🏆 Most Frequent Topics** - Leaderboards across all time
4. **🔥 Hourly Trends Heatmap** - Visual pattern analysis
5. **📉 Time Series Analysis** - Track multiple topics over time
6. **📊 Topic Distribution** - Pie charts & proportions

**Features:**
- ✅ Interactive sliders & filters
- ✅ Real-time chart updates
- ✅ Hover for details
- ✅ Download charts
- ✅ Mobile-friendly

---

## 📁 Project Structure

```
BDAAssignment/
├── app.py                      # Streamlit dashboard
├── mapreduce_simulator.py      # Python MapReduce
├── test_pipeline.py            # Test script
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Docker container
├── docker-compose.yml          # Docker orchestration
│
├── src/                        # Java MapReduce (Hadoop)
│   ├── TwitterMapper.java
│   ├── TwitterReducer.java
│   └── TwitterDriver.java
│
├── StandaloneMapper.java       # Standalone Java Mapper
├── StandaloneReducer.java      # Standalone Java Reducer
├── run_java_mapreduce.sh       # Java execution script
│
├── data/                       # Data files
│   ├── sample_input.txt        # Sample Twitter data
│   └── outputfile.txt          # MapReduce output
│
└── docs/                       # Documentation
    ├── QUICKSTART.md           # Quick start guide
    └── Report_M_Athar_221980010.pdf
```

---

## 🗺️ Pipeline Flow

```
Input: Twitter Data (hour, tweet_text)
  ↓
  ↓ Map Phase
  ↓ - Tokenize tweets
  ↓ - Filter stop words
  ↓ - Remove URLs/special chars
  ↓
  ↓ Shuffle & Sort
  ↓ - Group by hour
  ↓
  ↓ Reduce Phase
  ↓ - Count occurrences
  ↓ - Rank by frequency
  ↓ - Top 5 per hour
  ↓
Output: (hour, topic:count, ...)
  ↓
Streamlit Dashboard ← You are here!
  - Load data
  - Create charts
  - Interactive viz
```

---

## 🐹 Java MapReduce

### Original Hadoop Implementation

**Files:**
- `src/TwitterMapper.java` - Hadoop Mapper class
- `src/TwitterReducer.java` - Hadoop Reducer class
- `src/TwitterDriver.java` - Hadoop Job Driver

**Standalone Versions:**
- `StandaloneMapper.java` - Runs without Hadoop
- `StandaloneReducer.java` - Runs without Hadoop

### Map Phase Logic

```java
String tweet = parts[1].toLowerCase()
                   .replaceAll("https?://\\S+", "")    // Remove URLs
                   .replaceAll("[^a-z0-9#@\\s]", "")   // Remove special chars
                   .trim();

for (String token : tweet.split("\\s+")) {
    if (token.length() < 3 || STOPWORDS.contains(token)) continue;
    context.write(new Text(hour), new Text(token));
}
```

### Reduce Phase Logic

```java
List<Map.Entry<String, Integer>> sorted =
    new ArrayList<>(topicCounts.entrySet());
Collections.sort(sorted, (e1, e2) -> e2.getValue().compareTo(e1.getValue()));

for (int i = 0; i < Math.min(TOP_N, sorted.size()); i++) {
    Map.Entry<String, Integer> entry = sorted.get(i);
    topTopics.add(entry.getKey() + ":" + entry.getValue());
}
```

### Data Format

**Input:**
```
hour\t tweet_text
```

**Example:**
```
00	Just had a great time at the team meeting today
01	What do you know about acep conferences
```

**Output:**
```
hour\t topic1:count, topic2:count, topic3:count, ...
```

**Example:**
```
00	great:2, team:2, today:2, health:2, just:1
01	acep:2, hangout:2, get:2, what:1, know:1
```

---

## 🐍 Python MapReduce

**File:** `mapreduce_simulator.py`

Implements the same MapReduce logic in Python:
- Same tokenization
- Same filtering
- Same counting logic
- Same output format

**Run:**
```bash
python3 mapreduce_simulator.py
```

---

## 📊 Streamlit Dashboard

**File:** `app.py`

### Dependencies

```
streamlit>=1.28.0
pandas>=2.0.0
matplotlib>=3.8.0
seaborn>=0.13.0
numpy>=1.26.0
plotly>=5.18.0
```

### Features

**Sidebar:**
- 📌 Visualization type selector
- 🎛️ Hour slider (0-23)
- 🔢 Topic count slider (5-30)
- 🔍 Topic multi-selector

**Main Content:**
- 📈 Dynamic charts (Plotly)
- 📋 Data tables
- 💾 Export options
- 📱 Responsive design

---

## 🐳 Docker

### Docker Compose

**File:** `docker-compose.yml`

```yaml
services:
  streamlit-app:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8501:8501"
    restart: unless-stopped
```

### Dockerfile

**File:** `Dockerfile`

- Based on `python:3.11-slim`
- Installs dependencies
- Copies app files
- Runs Streamlit on port 8501

### Build & Run

```bash
# Build
docker build -t twitter-dashboard .

# Run
docker run -p 8501:8501 twitter-dashboard

# Or with Compose
docker compose up --build
```

---

## 🔄 Using Your Own Data

### Create Input File

```bash
nano data/my_data.txt
```

**Format:**
```
hour\t tweet_text
00	This is a tweet for hour 0
01	Another tweet for hour 1
12	Lunchtime tweets are great!
```

### Process with Python

```bash
# Edit mapreduce_simulator.py line 102
input_file = 'data/my_data.txt'

# Run
python3 mapreduce_simulator.py
```

### Process with Java

```bash
# Copy your data
cp my_data.txt data/sample_input.txt

# Run Java pipeline
./run_java_mapreduce.sh
```

### View in Streamlit

```bash
streamlit run app.py --server.port 8502
# Open: http://localhost:8502
```

---

## 🧪 Testing

### Run Test Suite

```bash
python3 test_pipeline.py
```

**Expected Output:**
```
✓ Loaded 24 hours of data
✓ Parsed 24 hours
✓ Found 80+ unique topics
✓ DataFrame shape: 24 hours × 80+ topics
✓ Total mentions: 100+
✓ Peak activity: Hour 0
✓ Top topic: '#morethanmedicine' (X times)
```

### Manual Checks

```bash
# Check input
head -5 data/sample_input.txt

# Check output
head -10 data/outputfile.txt

# Verify count
wc -l data/outputfile.txt

# Test Streamlit
streamlit run app.py --server.port 8502
```

---

## 🐛 Troubleshooting

### Port Already in Use

```bash
# Error: port 8501/8502 is in use

# Solution: Use different port
streamlit run app.py --server.port 8503

# Or kill process
lsof -ti:8501 | xargs kill -9
```

### Docker Not Running

```bash
# Start Docker
sudo systemctl start docker  # Linux
# Start Docker Desktop (macOS/Windows)

# Verify
docker info
```

### Java Not Found

```bash
# Check
java -version
javac -version

# Install (Ubuntu/Debian)
sudo apt-get install openjdk-11-jdk

# Install (macOS)
brew install openjdk@11
```

### No Data Loading

```bash
# Regenerate data
python3 mapreduce_simreduce.py
# OR
./run_java_mapreduce.sh

# Test
python3 test_pipeline.py
```

### Build Errors

```bash
# Clean build
docker compose build --no-cache
docker compose up --build

# Check Docker
docker info
```

---

## 📈 Performance

### Processing Speed

| Method | Speed | Setup | Use Case |
|--------|-------|-------|----------|
| **Python** | Medium | Easy | Quick testing |
| **Java Standalone** | Fast | Medium | Local development |
| **Java Hadoop** | Fast | Complex | Production cluster |
| **Docker** | Varies | Easy | Deployment |

### Typical Performance

- **Data Size**: 24 hours × 100 tweets/hour
- **Processing Time**: 1-5 seconds
- **Dashboard Load**: < 2 seconds
- **Chart Updates**: < 500ms

---

## 📚 Documentation

- **[QUICKSTART.md](docs/QUICKSTART.md)** - Detailed quick start guide
- **Java MapReduce** - See `src/` directory for implementation
- **Python Simulator** - See `mapreduce_simulator.py`
- **Streamlit App** - See `app.py`

### Resources

- [Streamlit Docs](https://docs.streamlit.io/)
- [Plotly Docs](https://plotly.com/python/)
- [Hadoop MapReduce](https://hadoop.apache.org/docs/)
- [Docker Docs](https://docs.docker.com/)

---

## 🎯 Key Features

✅ **Complete Pipeline** - MapReduce → Streamlit
✅ **Java Implementation** - Original Hadoop MapReduce
✅ **Python Alternative** - Portable simulator
✅ **Interactive Dashboard** - 6 visualization modes
✅ **Docker Ready** - One-command deployment
✅ **Sample Data** - Ready to test
✅ **Well Documented** - Clear guides
✅ **Production Ready** - Scalable architecture

---

## 🔮 Future Enhancements

- [ ] Real-time Twitter API
- [ ] User authentication
- [ ] PDF/CSV export
- [ ] Sentiment analysis
- [ ] Topic clustering
- [ ] Time comparisons
- [ ] Predictions with ML

---

## 📝 License

Educational project - Big Data Analytics (BDA) course

---

## 👨‍💻 Author

**M. Athar** - Student ID: 221980010

- Hadoop MapReduce implementation (Java)
- Data processing (Python)
- Streamlit dashboard
- Docker containerization

---

## 🎉 Get Started

```bash
# Choose one:

# Option 1: Python (easiest)
python3 mapreduce_simulator.py && streamlit run app.py --server.port 8502

# Option 2: Docker (production)
docker compose up --build

# Option 3: Java (learning)
./run_java_mapreduce.sh && streamlit run app.py --server.port 8502

# Then open: http://localhost:8501 or 8502
```

---

<p align="center">
  <strong>Built with ❤️ using Hadoop, Streamlit, and Docker</strong>
</p>

<p align="center">
  <a href="https://streamlit.io">Streamlit</a> •
  <a href="https://hadoop.apache.org">Hadoop</a> •
  <a href="https://docker.com">Docker</a> •
  <a href="https://plotly.com">Plotly</a>
</p>
