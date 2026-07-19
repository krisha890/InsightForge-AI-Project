import pandas as pd

def data_quality(df):

    report = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing": int(df.isnull().sum().sum()),
        "duplicates": int(df.duplicated().sum()),
        "numeric": len(df.select_dtypes(include="number").columns),
        "categorical": len(df.select_dtypes(exclude="number").columns),
    }

    return report


def quality_score(df):

    total_cells = df.shape[0] * df.shape[1]

    if total_cells == 0:
        return 0

    missing = df.isnull().sum().sum()
    duplicates = df.duplicated().sum()

    penalty = missing + (duplicates * df.shape[1])

    score = max(0, 100 - (penalty / total_cells) * 100)

    return round(score, 2)