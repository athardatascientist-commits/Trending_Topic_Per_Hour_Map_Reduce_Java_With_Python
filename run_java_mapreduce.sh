#!/bin/bash
# Java MapReduce Execution Script using Docker

echo "============================================"
echo "  🐹 JAVA MAPREDUCE PIPELINE"
echo "============================================"
echo ""
echo "This will:"
echo "  1. Compile Java MapReduce files"
echo "  2. Run the MapReduce job on sample data"
echo "  3. Generate output for Streamlit visualization"
echo ""

# Create Docker build script
cat > Dockerfile.compile << 'EOF'
FROM ubuntu:22.04

# Install Java
RUN apt-get update && \
    DEBIAN_FRONTEND=noninteractive apt-get install -y \
    openjdk-11-jdk \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /workspace

# Copy Java source files
COPY src/*.java /workspace/
COPY StandaloneMapper.java /workspace/
COPY StandaloneReducer.java /workspace/
COPY data/sample_input.txt /workspace/input.txt

# Compile Java files
RUN javac StandaloneMapper.java && \
    javac StandaloneReducer.java

# Create output directory
RUN mkdir -p /workspace/output

# Run MapReduce
# Step 1: Map phase
RUN java StandaloneMapper input.txt mapped.txt && \
    # Step 2: Reduce phase
    java StandaloneReducer mapped.txt output/final_output.txt

# Copy output
RUN cp output/final_output.txt /workspace/

# Keep container running
CMD ["cat", "/workspace/final_output.txt"]
EOF

echo "🐳 Building Docker image with Java and MapReduce..."
docker build -f Dockerfile.compile -t java-mapreduce .

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Docker build failed!"
    echo "   Please ensure Docker is running and try again."
    exit 1
fi

echo ""
echo "✅ Docker image built successfully!"
echo ""
echo "📊 Running Java MapReduce job..."
docker run --rm -v $(pwd)/data:/output java-mapreduce > data/outputfile.txt

if [ $? -eq 0 ]; then
    echo "✅ Java MapReduce execution complete!"
    echo ""
    echo "📋 Sample output:"
    head -10 data/outputfile.txt
    echo ""
    echo "🚀 Streamlit app can now be run with:"
    echo "   streamlit run app.py --server.port 8502"
else
    echo "❌ Execution failed!"
    exit 1
fi

# Cleanup
rm Dockerfile.compile

echo ""
echo "============================================"
echo "  ✅ COMPLETE!"
echo "============================================"
