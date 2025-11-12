import streamlit as st
import pandas as pd
import numpy as np

st.title("Line Chart")
st.write("Kelompok: 30")
st.markdown("""
* Muhammad Lutfi Alfian - 0110222078
* Ahmad Yasin - 0110222094
* Farhan Ijayansyah - 0110222089
  """  )

df = pd.DataFrame(
    np.random.randn(40,4),
    columns=["C1","C2","C3","C4"]
)
st.line_chart(df)

