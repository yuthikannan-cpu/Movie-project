
import pandas as pd

def load_movies(uploaded_file):
    df = pd.read_csv(uploaded_file)

    df.columns = df.columns.str.strip().str.lower()

    return df
