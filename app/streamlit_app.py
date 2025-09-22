import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# -----------------------------
# Load dataset
# -----------------------------
@st.cache_data   # cache to speed up loading
def load_data():
    try:
        df = pd.read_csv("data/metadata.csv")  # path relative to project root
    except:
        df = pd.read_csv("../data/metadata.csv")  # fallback if run inside app/
    return df

df = load_data()

# -----------------------------
# Page title
# -----------------------------
st.title("📊 CORD-19 Data Explorer")
st.write("Explore COVID-19 research papers from the CORD-19 dataset.")

# -----------------------------
# Data cleaning
# -----------------------------
# Ensure publish_time exists and convert to datetime
if "publish_time" in df.columns:
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year
else:
    st.error("Dataset missing 'publish_time' column.")
    st.stop()

# -----------------------------
# Sidebar filters
# -----------------------------
years = df["year"].dropna().unique()
years = sorted([int(y) for y in years if pd.notnull(y)])

if years:
    year = st.sidebar.selectbox("Select Year", years)
    filtered_df = df[df["year"] == year]
else:
    st.error("No valid years found in dataset.")
    st.stop()

st.write(f"### Papers Published in {year}: {len(filtered_df)}")

# -----------------------------
# WordCloud of paper titles
# -----------------------------
if "title" in filtered_df.columns:
    text = " ".join(filtered_df["title"].dropna().astype(str))
    if text.strip():
        wc = WordCloud(width=800, height=400, background_color="white").generate(text)
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.imshow(wc, interpolation="bilinear")
        ax.axis("off")
        st.pyplot(fig)
    else:
        st.info("No titles available for this year to generate a word cloud.")
else:
    st.warning("The dataset does not contain a 'title' column.")

# -----------------------------
# Show sample of the data
# -----------------------------
st.subheader("Sample Data")
st.write(filtered_df.head())

