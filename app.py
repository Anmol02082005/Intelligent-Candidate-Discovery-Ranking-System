import streamlit as st
import pandas as pd

# ======================================
# Page Configuration
# ======================================
st.set_page_config(
    page_title="Intelligent Candidate Discovery",
    page_icon="🤖",
    layout="wide"
)

# ======================================
# Title
# ======================================
st.title("🤖 Intelligent Candidate Discovery & Ranking")

st.markdown("""
### AI-Powered Recruitment Assistant

This system understands Job Descriptions, performs semantic search
over candidate profiles, and ranks candidates using hybrid AI scoring.

**Pipeline:**
JD Understanding → Embeddings → Semantic Search → Hybrid Ranking → Explainable Results
""")

# ======================================
# Load Results
# ======================================
df = pd.read_csv(
    "data/outputs/submission.csv"
)

# ======================================
# Metrics Dashboard
# ======================================
st.subheader("📊 Ranking Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Candidates Ranked",
        len(df)
    )

with col2:
    st.metric(
        "Top Score",
        round(
            df["score"].max(),
            4
        )
    )

with col3:
    st.metric(
        "Average Score",
        round(
            df["score"].mean(),
            4
        )
    )

with col4:
    st.metric(
        "Top Results Shown",
        min(20, len(df))
    )

# ======================================
# Success Message
# ======================================
st.success(
    "✅ AI analyzed the Job Description, searched through 100,000 candidate profiles, and generated an explainable ranked shortlist."
)

# ======================================
# Top Candidates Table
# ======================================
st.subheader("🏆 Top Ranked Candidates")

st.dataframe(
    df.head(20),
    width="stretch"
)

# ======================================
# Score Distribution
# ======================================
st.subheader("📈 Top Candidate Score Distribution")

chart_df = (
    df.head(20)
    .set_index("candidate_id")["score"]
)

st.bar_chart(chart_df)

# ======================================
# Candidate Inspector
# ======================================
st.subheader("🔍 Candidate Inspector")

candidate = st.selectbox(
    "Select Candidate",
    df["candidate_id"]
)

selected = df[
    df["candidate_id"] == candidate
].iloc[0]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Candidate ID",
        selected["candidate_id"]
    )

with col2:
    st.metric(
        "Rank",
        int(selected["rank"])
    )

with col3:
    st.metric(
        "Score",
        round(
            selected["score"],
            4
        )
    )

# ======================================
# Explanation (Optional)
# ======================================
if "explanation" in df.columns:
    st.subheader("🧠 Why This Candidate Was Recommended")

    st.info(
        selected["explanation"]
    )

# ======================================
# Download Submission
# ======================================
st.subheader("📥 Download Results")

csv = df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Ranked Candidates CSV",
    data=csv,
    file_name="submission.csv",
    mime="text/csv"
)

# ======================================
# Footer
# ======================================
st.markdown("---")

st.caption(
    "Built for India Run Hackathon | Intelligent Candidate Discovery & Ranking System 🚀"
)