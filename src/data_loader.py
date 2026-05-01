import pandas as pd

def load_ratings(path: str) -> pd.DataFrame:

    df = pd.read_csv(path, sep="\t", header=None)
    df.columns = [
        "userId", "movieId", "categoryId",
        "reviewId", "rating", "reviewDate"
    ]
    return df
