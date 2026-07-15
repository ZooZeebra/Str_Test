import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Первая страница")
st.header("Hello, worldz!")

def get_df():
    upl_file = st.file_uploader(
        "Выберите CSV-файл",
        type = ["csv"]
    )
    if "df" not in st.session_state:
        if upl_file is None:
            st.warning("Для начала работы загрузите файл")
            st.stop()
        else:
            st.info("Файл загружен")
            df = pd.read_csv(upl_file)
            with st.expander("DF"):
                category = st.selectbox(
                    "Выберите категорию",
                    df["category"].unique()
                )
                st.session_state["category"] = category
                st.dataframe(df)
            st.session_state["df"] = df
    else:
        df = st.session_state["df"]
    return df

df = get_df()