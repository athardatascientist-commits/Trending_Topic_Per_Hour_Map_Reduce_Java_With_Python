import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from collections import defaultdict, Counter
import os
import numpy as np

# Configure the page
st.set_page_config(
    page_title="Twitter Trending Topics Analytics",
    page_icon="🐦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1DA1F2;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #14171A;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1DA1F2;
    }
</style>
""", unsafe_allow_html=True)

def load_data(file_path):
    """Load and parse the MapReduce output data"""
    if not os.path.exists(file_path):
        st.error(f"File '{file_path}' not found in the current directory.")
        return None, None

    topic_data = defaultdict(dict)
    all_topics = Counter()
    total_tweets = 0

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                if "\t" not in line:
                    continue
                try:
                    hour, topics_str = line.strip().split("\t", 1)
                    hour = int(hour)
                    for topic_count in topics_str.split(","):
                        topic, count = topic_count.strip().split(":")
                        topic = topic.strip()
                        count = int(count)
                        topic_data[hour][topic] = count
                        all_topics[topic] += count
                        total_tweets += count
                except Exception as e:
                    st.warning(f"Skipping malformed line: {line.strip()[:50]}...")
    except Exception as e:
        st.error(f"Error reading file: {e}")
        return None, None

    df = pd.DataFrame(topic_data).fillna(0).astype(int).T
    df.index.name = "Hour"

    return df, all_topics, total_tweets

# Main title
st.markdown('<h1 class="main-header">🐦 Twitter Trending Topics Analytics</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 1.2rem;">Data generated from Hadoop MapReduce processing</p>', unsafe_allow_html=True)

# Load data
df, all_topics, total_tweets = load_data("data/outputfile.txt")

if df is not None:
    # Sidebar
    st.sidebar.title("📊 Dashboard Controls")

    # Show statistics
    st.sidebar.markdown("### Dataset Statistics")
    st.sidebar.metric("Total Hours Analyzed", len(df))
    st.sidebar.metric("Unique Topics", len(all_topics))
    st.sidebar.metric("Total Mentions", f"{total_tweets:,}")

    # Visualization options
    viz_type = st.sidebar.selectbox(
        "📌 Select Visualization",
        [
            "Overview Dashboard",
            "Top Topics by Hour",
            "Most Frequent Topics",
            "Hourly Trends Heatmap",
            "Time Series Analysis",
            "Topic Distribution"
        ]
    )

    # Overview Dashboard
    if viz_type == "Overview Dashboard":
        st.markdown('<h2 class="sub-header">📈 Overview Dashboard</h2>', unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric("Peak Hour Topic Count", df.sum(axis=1).max())
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric("Most Active Hour", df.sum(axis=1).idxmax())
            st.markdown('</div>', unsafe_allow_html=True)

        with col3:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            top_topic = all_topics.most_common(1)[0]
            st.metric("Top Topic Overall", f"{top_topic[0]} ({top_topic[1]})")
            st.markdown('</div>', unsafe_allow_html=True)

        # Summary bar chart
        st.subheader("📊 Hourly Activity Summary")
        hourly_totals = df.sum(axis=1)
        fig = px.bar(
            x=hourly_totals.index,
            y=hourly_totals.values,
            labels={'x': 'Hour of Day', 'y': 'Total Mentions'},
            color=hourly_totals.values,
            color_continuous_scale='Blues'
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, width='stretch')

    # Top Topics by Hour
    elif viz_type == "Top Topics by Hour":
        st.markdown('<h2 class="sub-header">🔍 Top Topics by Hour</h2>', unsafe_allow_html=True)

        col1, col2 = st.columns([1, 2])
        with col1:
            selected_hour = st.slider(
                "Select Hour",
                min_value=0,
                max_value=23,
                value=12,
                format="%02d:00"
            )
            st.write(f"Viewing data for hour **{selected_hour:02d}:00**")

        with col2:
            if selected_hour in df.index:
                top_topics_hour = df.loc[selected_hour].sort_values(ascending=False).head(10)
                fig = px.bar(
                    x=top_topics_hour.values,
                    y=top_topics_hour.index,
                    orientation='h',
                    labels={'x': 'Mentions', 'y': 'Topic'},
                    color=top_topics_hour.values,
                    color_continuous_scale='Reds'
                )
                fig.update_layout(yaxis={'categoryorder':'total ascending'})
                st.plotly_chart(fig, width='stretch')

                # Show data table
                with st.expander("📋 View Raw Data"):
                    st.dataframe(
                        pd.DataFrame({
                            'Topic': top_topics_hour.index,
                            'Count': top_topics_hour.values
                        })
                    )

    # Most Frequent Topics
    elif viz_type == "Most Frequent Topics":
        st.markdown('<h2 class="sub-header">🏆 Most Frequent Topics Overall</h2>', unsafe_allow_html=True)

        top_n = st.slider("Number of topics to display", 5, 30, 15)
        top_overall = pd.Series(all_topics).sort_values(ascending=False).head(top_n)

        col1, col2 = st.columns([2, 1])
        with col1:
            fig = px.bar(
                x=top_overall.values,
                y=top_overall.index,
                orientation='h',
                labels={'x': 'Total Mentions', 'y': 'Topic'},
                color=top_overall.values,
                color_continuous_scale='Greens'
            )
            fig.update_layout(yaxis={'categoryorder':'total ascending'})
            st.plotly_chart(fig, width='stretch')

        with col2:
            st.subheader("Top 5 Topics")
            for i, (topic, count) in enumerate(top_overall.head(5).items(), 1):
                st.metric(f"{i}. {topic}", f"{count} mentions")

    # Heatmap
    elif viz_type == "Hourly Trends Heatmap":
        st.markdown('<h2 class="sub-header">🔥 Hourly Trends Heatmap</h2>', unsafe_allow_html=True)

        top_n = st.slider("Number of top topics to display", 5, 20, 10)
        top_topics = pd.Series(all_topics).sort_values(ascending=False).head(top_n).index
        heatmap_data = df[top_topics]

        fig = px.imshow(
            heatmap_data,
            labels=dict(x="Topic", y="Hour", color="Mentions"),
            x=top_topics,
            y=heatmap_data.index,
            color_continuous_scale="Viridis",
            aspect="auto"
        )
        fig.update_layout(
            height=600,
            xaxis={'tickangle': 45},
            yaxis={'tickmode': 'array', 'tickvals': list(range(24))}
        )
        st.plotly_chart(fig, width='stretch')

    # Time Series Analysis
    elif viz_type == "Time Series Analysis":
        st.markdown('<h2 class="sub-header">📉 Time Series Analysis</h2>', unsafe_allow_html=True)

        selected_topics = st.multiselect(
            "Select topics to track",
            options=list(all_topics.keys()),
            default=list(pd.Series(all_topics).sort_values(ascending=False).head(3).index)
        )

        if selected_topics:
            fig = go.Figure()
            for topic in selected_topics:
                if topic in df.columns:
                    fig.add_trace(go.Scatter(
                        x=df.index,
                        y=df[topic],
                        mode='lines+markers',
                        name=topic,
                        line=dict(width=2)
                    ))

            fig.update_layout(
                title=f"Trending Pattern: {', '.join(selected_topics)}",
                xaxis_title="Hour of Day",
                yaxis_title="Mentions",
                height=500,
                hovermode='x unified'
            )
            st.plotly_chart(fig, width='stretch')

            # Show statistics for selected topics
            st.subheader("📊 Topic Statistics")
            stats_data = []
            for topic in selected_topics:
                if topic in df.columns:
                    stats_data.append({
                        'Topic': topic,
                        'Total': df[topic].sum(),
                        'Peak Hour': df[topic].idxmax(),
                        'Peak Count': df[topic].max(),
                        'Avg per Hour': round(df[topic].mean(), 2)
                    })
            st.dataframe(pd.DataFrame(stats_data))

    # Topic Distribution
    elif viz_type == "Topic Distribution":
        st.markdown('<h2 class="sub-header">📊 Topic Distribution</h2>', unsafe_allow_html=True)

        top_n = st.slider("Number of topics", 5, 20, 10)
        top_overall = pd.Series(all_topics).sort_values(ascending=False).head(top_n)
        other_count = sum(all_topics.values()) - sum(top_overall.values)

        # Pie chart
        labels = list(top_overall.index) + ['Others']
        values = list(top_overall.values) + [other_count]

        fig = px.pie(
            values=values,
            names=labels,
            title=f"Topic Distribution (Top {top_n} + Others)"
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, width='stretch')

else:
    st.error("Failed to load data. Please check if 'data/outputfile.txt' exists in the app directory.")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #8899A6;'>"
    "Built with Streamlit | Data from Hadoop MapReduce"
    "</p>",
    unsafe_allow_html=True
)
