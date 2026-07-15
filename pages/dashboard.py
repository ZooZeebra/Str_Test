import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Вторая страница")
st.header("Hello, worldz!")


if "df" not in st.session_state:
    st.warning("No df found in session_state")
    st.stop()

df = st.session_state["df"]

def draw_bar(df):
    fig, ax = plt.subplots()
    sns.barplot(data = df, x = "customer_gender", y = "revenue", estimator = sum, ax = ax)
    st.pyplot(fig)

draw_bar(df)