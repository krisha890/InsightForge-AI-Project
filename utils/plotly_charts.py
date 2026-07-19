import plotly.express as px
import streamlit as st


def interactive_chart(df):

    numeric_columns = df.select_dtypes(include="number").columns.tolist()

    if not numeric_columns:
        st.warning("No numeric columns found.")
        return

    chart_type = st.selectbox(
        "📈 Select Chart",
        ["Bar", "Histogram", "Box", "Scatter", "Line"]
    )

    column = st.selectbox(
        "📊 Select Numeric Column",
        numeric_columns
    )

    if chart_type == "Bar":

        fig = px.bar(
            x=df.index,
            y=df[column],
            labels={"x": "Index", "y": column},
            title=f"{column} Bar Chart"
        )

    elif chart_type == "Histogram":

        fig = px.histogram(
            df,
            x=column,
            title=f"{column} Distribution"
        )

    elif chart_type == "Box":

        fig = px.box(
            df,
            y=column,
            title=f"{column} Box Plot"
        )

    elif chart_type == "Scatter":

        fig = px.scatter(
            df,
            x=df.index,
            y=column,
            title=f"{column} Scatter Plot"
        )

    else:

        fig = px.line(
            df,
            y=column,
            title=f"{column} Line Chart"
        )

    st.plotly_chart(fig, use_container_width=True)