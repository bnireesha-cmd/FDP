import streamlit as st
import pandas as pd
# page title
st.title("Streamlit ")

st.header("Exploring data")
data={
    "Name":["Alice","Bob","Charlie","David"],
    "Age":[24,30,22,35],
    "score":[85,90,78,92]
}
df=pd.DataFrame(data)
st.dataframe(df)
st.subheader("displaying Summary data")
summary=df.describe()
st.table(summary)
