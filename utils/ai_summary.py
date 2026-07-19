import pandas as pd

def generate_ai_insights(df, quality_score):

    insights = []

    # Dataset size
    insights.append(
        f"The dataset contains {df.shape[0]} rows and {df.shape[1]} columns."
    )

    # Missing values
    missing = df.isnull().sum().sum()

    if missing == 0:
        insights.append("No missing values were detected.")
    else:
        insights.append(f"{missing} missing values were found in the dataset.")

    # Duplicate rows
    duplicates = df.duplicated().sum()

    if duplicates == 0:
        insights.append("No duplicate rows were found.")
    else:
        insights.append(f"{duplicates} duplicate rows were detected.")

    # Numeric analysis
    numeric = df.select_dtypes(include="number")

    if not numeric.empty:

        means = numeric.mean()

        highest = means.idxmax()
        lowest = means.idxmin()

        insights.append(
            f"'{highest}' has the highest average value."
        )

        insights.append(
            f"'{lowest}' has the lowest average value."
        )

    # Quality recommendation
    if quality_score >= 90:
        insights.append(
            "Overall dataset quality is excellent and ready for analysis."
        )

    elif quality_score >= 70:
        insights.append(
            "Dataset quality is good, but some cleaning is recommended."
        )

    else:
        insights.append(
            "Dataset requires cleaning before further analysis."
        )

    return insights