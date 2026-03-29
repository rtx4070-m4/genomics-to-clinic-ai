
import streamlit as st
import pandas as pd

st.title("Genomics-to-Clinic AI Dashboard")

uploaded = st.file_uploader("Upload clinical dataset CSV")

if uploaded:
    df = pd.read_csv(uploaded)
    st.write(df.head())
    st.bar_chart(df['efficacy_score'])
