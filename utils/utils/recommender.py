
import pandas as pd

def recommend_movies(df, language, genres, watched_list):

    movies = df.copy()

    # Filter by language
    movies = movies[
        movies["language"].astype(str).str.lower() == str(language).lower()
    ]

    # Find genre column
    genre_column = "genre" if "genre" in movies.columns else "genres"

    # Filter by selected mood/genre
    movies = movies[
        movies[genre_column].astype(str).apply(
            lambda x: any(
                genre.lower() in x.lower()
                for genre in genres
            )
        )
    ]

    # Exclude already watched movies
    movies = movies[
        ~movies["title"].astype(str).str.lower().isin(
            [movie.lower() for movie in watched_list]
        )
    ]

    # Sort by rating
    movies["rating"] = pd.to_numeric(
        movies["rating"], errors="coerce"
    )

    movies = movies.sort_values(
        by="rating", ascending=False
    )

    return movies.head(10)
