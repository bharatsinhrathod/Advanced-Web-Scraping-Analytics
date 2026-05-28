import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Quotes Analytics Dashboard",
    layout="wide"
)

st.title("📊 Quotes Analytics Dashboard")

df = pd.read_excel("quotes_data.xlsx")

st.subheader("Dataset Preview")

st.dataframe(df)

st.subheader("Dataset Information")

col1, col2, col3 = st.columns(3)

col1.metric("Total Quotes", len(df))

col2.metric("Total Authors", df["Author"].nunique())

all_tags = []

for tags in df["Tags"]:
    tag_list = str(tags).split(",")

    for tag in tag_list:
        all_tags.append(tag.strip())

col3.metric("Total Tags", len(set(all_tags)))

st.subheader("Top 10 Authors")

author_counts = df["Author"].value_counts().head(10)

fig1, ax1 = plt.subplots(figsize=(10, 5))

author_counts.plot(kind="bar", ax=ax1)

ax1.set_xlabel("Authors")

ax1.set_ylabel("Quotes Count")

ax1.set_title("Top Authors by Number of Quotes")

st.pyplot(fig1)

st.subheader("Top Tags Analysis")

tag_series = pd.Series(all_tags)

top_tags = tag_series.value_counts().head(10)

fig2, ax2 = plt.subplots(figsize=(8, 8))

top_tags.plot(kind="pie", autopct="%1.1f%%", ax=ax2)

ax2.set_ylabel("")

ax2.set_title("Top Tags Distribution")

st.pyplot(fig2)

st.subheader("Filter Quotes by Author")

authors = df["Author"].unique()

selected_author = st.selectbox(
    "Select Author",
    authors
)

filtered_df = df[df["Author"] == selected_author]

st.dataframe(filtered_df)

st.success("Dashboard Loaded Successfully!")