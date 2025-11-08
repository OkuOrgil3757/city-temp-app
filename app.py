import streamlit as st
import pandas as pd

st.title("City Temperature Visualizer")

data = {
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Ulaanbaatar": [-20, -15, -5, 5, 12, 18],
    "Tokyo": [5, 6, 10, 15, 20, 24],
    "London": [4, 5, 7, 10, 13, 18],
}

df = pd.DataFrame(data)

city = st.selectbox("Choose a city:", ["Ulaanbaatar", "Tokyo", "London"])
chart_type = st.radio("Choose chart type:", ["Line Chart", "Bar Chart"])

chart_data = df[["month", city]]

st.write(f"### Monthly Temperatures in {city}")

if chart_type == "Line Chart":
    st.line_chart(chart_data, x="month", y=city)
else:
    st.bar_chart(chart_data, x="month", y=city)

st.write("### Data Table")
st.dataframe(chart_data)

st.write("### Summary Statistics")
st.write(chart_data.describe())
