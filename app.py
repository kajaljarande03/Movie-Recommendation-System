import streamlit as st
import pandas as pd
from recommendation import recommend

movies = pd.read_csv("movies.csv")

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 Movie Recommendation System")

st.write("Select a movie and get recommendations")

movie_name = st.selectbox(
    "Choose a Movie",
    movies["title"].values
)

if st.button("Recommend Movies"):
    recommendations = recommend(movie_name)

    st.success("Recommended Movies")

    for movie in recommendations:
        st.write("⭐", movie)