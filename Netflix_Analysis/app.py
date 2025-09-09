import streamlit as st
import pandas as pd
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# =======================
# Load Data
# =======================
@st.cache_data
def load_data():
    df = pd.read_csv("netflix_titles.csv")
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added'].dt.year
    return df

df = load_data()

# =======================
# Sidebar Navigation
# =======================
st.set_page_config(page_title="Netflix Analysis Dashboard", page_icon="🎬", layout="wide")

st.sidebar.title("📺 Netflix Dashboard")
menu = st.sidebar.radio("Navigate", ["🏠 Overview", "📊 Content Insights", "📈 Trends", "🎭 Genres & People"])

# =======================
# Overview Page
# =======================
if menu == "🏠 Overview":
    st.title("🎬 Netflix Analysis Dashboard")
    st.markdown("An interactive dashboard to explore Netflix shows and movies dataset.")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Titles", len(df))
    col2.metric("Movies", len(df[df['type']=="Movie"]))
    col3.metric("TV Shows", len(df[df['type']=="TV Show"]))
    col4.metric("Countries", df['country'].nunique())

    st.subheader("Top Countries with Most Titles")
    country_data = df['country'].value_counts().head(10)
    fig = px.bar(country_data, x=country_data.index, y=country_data.values, 
                 labels={'x': "Country", 'y': "Count"}, color=country_data.values,
                 color_continuous_scale="reds")
    st.plotly_chart(fig, use_container_width=True)

# =======================
# Content Insights Page
# =======================
elif menu == "📊 Content Insights":
    st.title("📊 Content Insights")

    st.subheader("Movies vs TV Shows")
    type_data = df['type'].value_counts()
    fig1 = px.pie(values=type_data.values, names=type_data.index, hole=0.4,
                  color=type_data.index, color_discrete_map={"Movie":"red", "TV Show":"black"})
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Top 10 Directors")
    top_directors = df['director'].dropna().str.split(",").explode().str.strip().value_counts().head(10)
    fig2 = px.bar(top_directors, x=top_directors.index, y=top_directors.values, text=top_directors.values)
    st.plotly_chart(fig2, use_container_width=True)

# =======================
# Trends Page
# =======================
elif menu == "📈 Trends":
    st.title("📈 Netflix Trends Over Time")

    st.subheader("Content Added by Year")
    year_data = df['year_added'].value_counts().sort_index()
    fig3 = px.line(x=year_data.index, y=year_data.values, markers=True,
                   labels={"x":"Year", "y":"Titles Added"})
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Content Added by Month")
    month_data = df['date_added'].dt.month.value_counts().sort_index()
    fig4 = px.bar(x=month_data.index, y=month_data.values,
                  labels={"x":"Month", "y":"Titles Added"})
    st.plotly_chart(fig4, use_container_width=True)

# =======================
# Genres & People Page
# =======================
elif menu == "🎭 Genres & People":
    st.title("🎭 Genres & People Analysis")

    st.subheader("Top 15 Genres")
    genres = df['listed_in'].str.split(",").explode().str.strip().value_counts().head(15)
    fig5 = px.bar(genres, x=genres.index, y=genres.values, text=genres.values)
    st.plotly_chart(fig5, use_container_width=True)

    st.subheader("Wordcloud of Descriptions")
    text = " ".join(df['description'].dropna().tolist())
    wc = WordCloud(width=800, height=400, background_color="black", colormap="Reds").generate(text)

    fig, ax = plt.subplots(figsize=(10,5))
    ax.imshow(wc, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)
