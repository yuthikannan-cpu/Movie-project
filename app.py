
import streamlit as st
import pandas as pd
from utils.data_handler import load_movies
from utils.recommender import recommend_movies

st.title("🎬 Movie Recommendation Assistant")

st.write("Find movies based on your mood!")

uploaded_file = st.file_uploader("Upload movies.csv", type=["csv"])

if uploaded_file:
    try:
        df = load_movies(uploaded_file)

        st.success("Movies loaded successfully!")

        st.dataframe(df)

        language = st.selectbox(
            "Choose Language",
            df["language"].unique()
        )

        mood = st.selectbox(
            "Choose Your Mood",
            ["Happy", "Thrilling", "Romantic", "Emotional"]
        )

        mood_genres = {
            "Happy": ["Comedy"],
            "Thrilling": ["Thriller", "Action"],
            "Romantic": ["Romance"],
            "Emotional": ["Drama"]
        }

        watched = st.text_input(
            "Already watched movies (separate with commas)"
        )

        if st.button("Recommend Movies"):

            watched_list = [
                x.strip() for x in watched.split(",") if x.strip()
            ]

            results = recommend_movies(
                df, language, mood_genres[mood], watched_list
            )

            if results.empty:
                st.warning("No matching movies found.")
            else:
                st.subheader("Top Movie Recommendations")

                for _, movie in results.iterrows():
                    st.write("###", movie["title"])
                    st.write("Year:", movie["year"])
                    st.write("Rating:", movie["rating"])
                    st.write("Plot:", movie["plot"])
                    st.divider()

    except Exception as e:
        st.error(str(e))
