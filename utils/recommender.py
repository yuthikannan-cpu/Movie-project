
import pandas as pd

def recommend_movies(df, language, genres, watched_list):

    movies = df.copy()

    # Filter by language
    if "language" in movies.columns:
        movies = movies[
            movies["language"].astype(str).str.lower()
            == str(language).lower()
        ]

    # Find genre column
    genre_column = "genre" if "genre" in movies.columns else "genres"

    if genre_column in movies.columns:
        movies = movies[
            movies[genre_column].astype(str).apply(
                lambda x: any(
                    genre.lower() in x.lower()
                    for genre in genres
                )
            )
        ]

    # Remove watched movies
    if "title" in movies.columns:
        watched = [str(m).lower() for m in watched_list]

        movies = movies[
            ~movies["title"].astype(str).str.lower().isin(watched)
        ]

    # Sort by rating
    if "rating" in movies.columns:
        movies["rating"] = pd.to_numeric(
            movies["rating"], errors="coerce"
        )
        movies = movies.sort_values(
            by="rating", ascending=False
        )

    return movies.head(10)
