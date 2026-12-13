# NFL Quarterback Performance Dashboard
# CMPS360 - Assignment 8 Part 2
# Josh Grenninger

import pandas as pd
import streamlit as st
from pathlib import Path

# Configure dashboard
st.set_page_config(
    page_title="NFL QB Performance",
    layout="wide"
)

st.title("NFL Quarterback Performance Dashboard")
st.subheader("AFC North vs. AFC South")
st.caption("2026 NFL Regular Season - Dataset Snapshot")

# Load quarterback data
df = pd.read_csv(Path(__file__).with_name("players.csv"))

# Calculate passing yards per game
df["YardsPerGame"] = (
    df["PassYards"] / df["Games"]
).round(2)

# Sidebar division filter
st.sidebar.header("Dashboard Filters")

divisions = sorted(df["Division"].unique())

selected_divisions = st.sidebar.multiselect(
    "Select Division",
    divisions,
    default=divisions
)

filtered = df[df["Division"].isin(selected_divisions)]

# Sidebar team filter
teams = sorted(filtered["Team"].unique())

selected_teams = st.sidebar.multiselect(
    "Select Team",
    teams,
    default=teams
)

filtered = filtered[filtered["Team"].isin(selected_teams)]

# Handle empty filter results
if filtered.empty:
    st.warning("Please select at least one division and team.")
    st.stop()

# Key performance indicators
st.header("Quarterback Statistics")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Quarterbacks", len(filtered))

c2.metric(
    "Passing Yards",
    f'{filtered["PassYards"].sum():,}'
)

c3.metric(
    "Touchdowns",
    int(filtered["TD"].sum())
)

c4.metric(
    "Interceptions",
    int(filtered["INT"].sum())
)

# Bar chart
st.subheader("Passing Yards by Quarterback")

st.bar_chart(
    filtered.set_index("Player")["PassYards"]
)

# Scatter chart
st.subheader("Touchdowns vs. Interceptions")

st.scatter_chart(
    filtered,
    x="INT",
    y="TD",
    color="Division"
)

# Passing yards per game
st.subheader("Passing Yards Per Game")

st.bar_chart(
    filtered.set_index("Player")["YardsPerGame"]
)

# Quarterback leaderboard
st.subheader("Quarterback Leaderboard")

st.dataframe(
    filtered.sort_values("PassYards", ascending=False),
    hide_index=True
)

# Download filtered statistics
st.download_button(
    "Download Quarterback Statistics",
    filtered.to_csv(index=False),
    "filtered_players.csv",
    "text/csv"
)