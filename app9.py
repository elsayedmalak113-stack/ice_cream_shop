import pandas as pd
import streamlit as st 

st.set_page_config(page_title="My Data Quest", layout="wide")

st.markdown(
    "<h1 style='color: #800020; font-family:Comic Sans MS; font-weight: 700; text-align: center;'>Does Higher Temperature Lead To More Ice Cream Being Sold?</h1>",
    unsafe_allow_html=True
)
st.caption("By Malak · Dataset: Ice Cream Shop")


@st.cache_data
def load_data():
    return pd.read_csv("ice_cream_shop.csv")
df = load_data()

with st.expander("Peek at the raw data"):
    st.dataframe(df.head(366))
    st.write("Missing values:", df.isna().sum())



clean = df.copy()
clean["date"] = pd.to_datetime(clean["date"])
clean = clean.drop_duplicates()

st.markdown(
    "<h3 style='font-family: Comic Sans MS; '>What I cleaned</h3>",
    unsafe_allow_html=True)
st.write("I changed the date column into a date format and removed duplicate rows.")

st.markdown(
    "<h3 style='font-family: Comic Sans MS; '>What my data shows</h3>",
    unsafe_allow_html=True)


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.image("Screenshot 2026-12-04 220238.png", width=100, caption="Strawberry Ice Cream")

with col2:
    st.image("cchocolater.png", width=100, caption="Chocolate Ice Cream")

with col3:
    st.image("Screenshot 2026-12-04 220306.png", width=100, caption="Vanilla Ice Cream")

with col4:
    st.image("tteea.jpg", width=200, caption="Hot Drink")


st.markdown(
    "<h3 style='font-family: Comic Sans MS; '>Ice Cream Sales: Weekdays vs Weekends</h3>",
    unsafe_allow_html=True)
weekend_sales = clean.groupby("is_weekend")["ice_creams_sold"].mean()

weekend_sales.index = ["Weekdays", "Weekends"]

st.line_chart(weekend_sales)

col1, col2 = st.columns(2)

with col1:
    st.markdown(
    "<h3 style='font-family: Comic Sans MS; '>Ice Cream Sales by Month</h3>",
    unsafe_allow_html=True)
    monthly_ice = clean.groupby("month")["ice_creams_sold"].sum()
    st.bar_chart(monthly_ice)

with col2:
    st.markdown(
    "<h3 style='font-family: Comic Sans MS; '>Hot Drink Sales by Month</h3>",
    unsafe_allow_html=True)
    monthly_hot = clean.groupby("month")["hot_drinks_sold"].sum()
    st.dataframe(monthly_hot)

st.markdown(
    "<h3 style='font-family: Comic Sans MS; '>Temperature and Ice Cream Sales</h3>",
    unsafe_allow_html=True)
st.scatter_chart(clean, x="temperature_c", y="ice_creams_sold")

st.markdown(
    "<h3 style='font-family: Comic Sans MS; '>The answer</h3>",
    unsafe_allow_html=True)
correlation = clean["temperature_c"].corr(clean["ice_creams_sold"])

st.success(f"The correlation between temperature and ice cream sales is {correlation:.2f}.This shows that warmer temperatures lead to higher ice cream sales.")







