import pandas as pd


def get_data():

    df = pd.read_csv("../data/games.csv")

    return df

def get_rating_diff():

    df = get_data()

    df["rating_diff"] = df["white_rating"] - df["black_rating"]

    return df
