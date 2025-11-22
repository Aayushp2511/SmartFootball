import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# ------------------------------------
# Streamlit Page Configuration
# ------------------------------------
st.set_page_config(
    page_title="European Premier League Analysis & Prediction ⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)



# ------------------------------------

# ------------------------------------

sample_data = pd.read_csv("data/final_dataset.csv").head(15)



# ------------------------------------
# Sample Visualization
# ------------------------------------
st.markdown("### ⚽ Goals Distribution (Sample Visualization)")
fig = px.histogram(
    sample_data,
    x='FTHG',
    color='FTR',
    title="Distribution of Full-Time Home Goals by Match Result",
    nbins=10,
    hover_data=['AwayTeam', 'HomeTeam']
)
st.plotly_chart(fig, use_container_width=True)

# ------------------------------------
# European Premier League Insights
# ------------------------------------
st.markdown("---")
st.header("🏆 European Premier League Insights 2023–24")

st.markdown("""
The **European Premier League (EPL)** represents the highest level of competitive football across Europe’s elite clubs.  
It features teams with world-class players, advanced tactics, and intense rivalries that shape the global football landscape.  

Below is an analytical snapshot of the **2023–24 season**, showcasing team performance metrics, standings, and scoring trends.
""")

# European Premier League Table
league_data = pd.DataFrame({
    "Position": [1, 2, 3, 4, 5, 6],
    "Team": ["Manchester City", "Arsenal", "Liverpool", "Aston Villa", "Tottenham", "Newcastle United"],
    "League": ["Premier League", "Premier League", "Premier League", "Premier League", "Premier League", "Premier League"],
    "Played": [10, 10, 10, 10, 10, 10],
    "Won": [8, 7, 6, 6, 5, 4],
    "Drawn": [1, 2, 3, 2, 3, 4],
    "Lost": [1, 1, 1, 2, 2, 2],
    "GF": [26, 22, 21, 18, 17, 15],
    "GA": [8, 9, 10, 12, 13, 14],
    "GD": [18, 13, 11, 6, 4, 1],
    "Points": [25, 23, 21, 20, 18, 16]
})


st.subheader("📈 Current League Standings (Top 6 Teams)")
st.dataframe(league_data, use_container_width=True)

# ------------------------------------
# League Visualizations
# ------------------------------------
col1, col2 = st.columns(2)

with col1:
    fig_goals = px.bar(
        league_data,
        x="Team",
        y=["GF", "GA"],
        barmode='group',
        title="Goals Scored vs Goals Conceded",
        text_auto=True
    )
    st.plotly_chart(fig_goals, use_container_width=True)

with col2:
    fig_points = px.pie(
        league_data,
        names="Team",
        values="Points",
        title="Points Share Among Top Teams"
    )
    st.plotly_chart(fig_points, use_container_width=True)

# Trend line for points growth (simulate progression)
matchdays = np.arange(1, 11)
trend_data = pd.DataFrame({
    "Matchday": np.tile(matchdays, 6),
    "Points": np.concatenate([
        np.linspace(3, 25, 10),  # Man City
        np.linspace(2, 23, 10),  # Arsenal
        np.linspace(2, 21, 10),  # Liverpool
        np.linspace(2, 20, 10),  # Villa
        np.linspace(1, 18, 10),  # Tottenham
        np.linspace(1, 16, 10)   # Newcastle
    ]),
    "Team": np.repeat(["Manchester City", "Arsenal", "Liverpool", "Aston Villa", "Tottenham", "Newcastle United"], 10)
})

fig_trend = px.line(
    trend_data,
    x="Matchday",
    y="Points",
    color="Team",
    title="🏃 Points Progression Over the Season",
    markers=True
)
st.plotly_chart(fig_trend, use_container_width=True)

# ------------------------------------
# Footer
# ------------------------------------

