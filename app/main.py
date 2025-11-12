import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Solar Potential Dashboard")

country_files = {
    "Benin": "notebooks/data/benin_clean.csv",
    "Sierra Leone": "notebooks/data/sierra_leone_clean.csv",
    "Togo": "notebooks/data/togo_clean.csv"
}

selected = st.multiselect("Select countries", list(country_files.keys()), default=list(country_files.keys()))
metric = st.selectbox("Select metric", ["GHI", "DNI", "DHI"])

dfs = []
for country in selected:
    df = pd.read_csv(country_files[country])
    df["Country"] = country
    dfs.append(df)

if dfs:
    df_all = pd.concat(dfs)
    fig, ax = plt.subplots()
    sns.boxplot(data=df_all, x="Country", y=metric, ax=ax)
    st.pyplot(fig)

    st.write("### Summary Table")
    st.dataframe(df_all.groupby("Country")[metric].agg(["mean", "median", "std"]).round(2))