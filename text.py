import streamlit as st
import pandas as pd
import numpy as np

st.title("Streamlit Demo App")

st.write("This is a simple streamlit app deployed on streamlit cloud.")

name=st.text_input("Enter your name")

if name:
    st.success(f"Hello {name}, welcome to streamlit!")

number=st.slider("Select a number",1,100)
st.write("Square of the number is:",number**2)

data=pd.DataFrame(
    np.random.randn(20,3),
    columns=["A", "B", "C"]

)

st.subheader("Sample Data")
st.dataframe(data)

st.subheader("Line Chart")
st.line_chart(data)