import pandas as pd

def remove_duplicates(df):
    return df.drop_duplicates()

def fill_missing_mean(df):
    new_df = df.copy()

    numeric = new_df.select_dtypes(include="number").columns

    for col in numeric:
        new_df[col] = new_df[col].fillna(new_df[col].mean())

    return new_df

def fill_missing_median(df):
    new_df = df.copy()

    numeric = new_df.select_dtypes(include="number").columns

    for col in numeric:
        new_df[col] = new_df[col].fillna(new_df[col].median())

    return new_df

def drop_missing(df):
    return df.dropna()