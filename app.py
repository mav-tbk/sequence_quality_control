#streamlit

import streamlit as st
import requests
import pandas as pd

st.title("Fasta Analyzer")

st.write("Display GC ratio and absolute number of N bases of your sequences in graphs")

api_url = "http://127.0.0.1:8000/analyze-fasta"

uploaded_file = st.file_uploader("Upload a FASTA file (may contain several sequences)"
    , type="fasta")

if uploaded_file is not None and st.button("Analyze"):
    response = requests.post(api_url, files={"file":uploaded_file})

    response = response.json()

    df = pd.DataFrame(response)

    st.bar_chart(df, x="id", y="gc", y_label="GC ratio")

    st.bar_chart(df, x="id", y="n", y_label="N")