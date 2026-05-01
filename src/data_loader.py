import pandas as pd

def load_ratings(path):
    df = pd.read_csv(path, sep=",", header=None, engine="python", encoding="utf-8-sig")
    df.columns = ["userId", "movieId", "categoryId", "reviewId", "rating", "reviewDate"]
    return df
