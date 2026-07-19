import pandas as pd
import plotly.express as px


def correlation_heatmap(df):

    numeric = df.select_dtypes(include="number")

    if numeric.shape[1] < 2:
        return None

    corr = numeric.corr()

    fig = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        aspect="auto",
        title="Correlation Heatmap"
    )

    return fig


def missing_values_chart(df):

    missing = df.isnull().sum()

    missing = missing[missing > 0]

    if missing.empty:
        return None

    fig = px.bar(
        x=missing.index,
        y=missing.values,
        labels={
            "x": "Columns",
            "y": "Missing Values"
        },
        title="Missing Values"
    )

    return fig


def distribution_chart(df, column):

    
    fig = px.histogram(
        df,
        x=column,
        nbins=30,
        title=f"Distribution of {column}"
    )

    return fig


def box_plot(df, column):

    fig = px.box(
        df,
        y=column,
        points="outliers",
        title=f"Outlier Detection - {column}"
    )

    fig.update_layout(height=500)

    return fig