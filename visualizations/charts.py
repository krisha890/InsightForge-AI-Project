import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

sns.set_style("whitegrid")


def plot_bar(df):

    numeric = df.select_dtypes(include="number")

    if numeric.empty:
        return

    fig, ax = plt.subplots(figsize=(8,5))

    numeric.mean().plot(kind="bar", ax=ax)

    ax.set_title("Average Value of Numeric Columns")

    st.pyplot(fig)


def plot_histograms(df):

    numeric = df.select_dtypes(include="number")

    if numeric.empty:
        return

    for column in numeric.columns:

        fig, ax = plt.subplots(figsize=(6,4))

        ax.hist(df[column], bins=8)

        ax.set_title(f"{column} Distribution")

        st.pyplot(fig)


def plot_box(df):

    numeric = df.select_dtypes(include="number")

    if numeric.empty:
        return

    fig, ax = plt.subplots(figsize=(8,4))

    sns.boxplot(data=numeric, ax=ax)

    ax.set_title("Outlier Detection")

    st.pyplot(fig)


def plot_heatmap(df):

    numeric = df.select_dtypes(include="number")

    if numeric.empty:
        return

    fig, ax = plt.subplots(figsize=(6,5))

    sns.heatmap(
        numeric.corr(),
        annot=True,
        cmap="Blues",
        ax=ax
    )

    ax.set_title("Correlation Heatmap")

    st.pyplot(fig)


def plot_pie(df):

    categorical = df.select_dtypes(include="object")

    if categorical.empty:
        return

    column = categorical.columns[0]

    fig, ax = plt.subplots(figsize=(6,6))

    df[column].value_counts().head(5).plot(
        kind="pie",
        autopct="%1.1f%%",
        ax=ax
    )

    ax.set_ylabel("")

    ax.set_title(column)

    st.pyplot(fig)