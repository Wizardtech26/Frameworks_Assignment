import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("data/metadata_cleaned.csv")
    return df

st.title("CORD-19 Metadata Analysis")
st.write("Interactive visualizations of COVID-19 research data.")

df = load_data()

# Show dataset sample
st.subheader("Sample Data")
st.dataframe(df.head())

# Publications per year
st.subheader("Publications per Year")
pubs_per_year = df["year"].value_counts().sort_index()
fig, ax = plt.subplots()
sns.lineplot(x=pubs_per_year.index, y=pubs_per_year.values, ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Publications")
st.pyplot(fig)

# Top journals
st.subheader("Top Journals")
top_journals = df["journal"].value_counts().head(10)
fig, ax = plt.subplots()
sns.barplot(y=top_journals.index, x=top_journals.values, ax=ax)
ax.set_xlabel("Number of Papers")
ax.set_ylabel("Journal")
st.pyplot(fig)

# Word cloud for titles
st.subheader("Word Cloud of Titles")
text = " ".join(df["title"].dropna().tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
fig, ax = plt.subplots(figsize=(10, 5))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)
