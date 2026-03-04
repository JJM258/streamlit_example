import streamlit as st
import pandas as pd
import numpy as np
import time

 st.write("This is sample data:")

 df = pd.DataFrame({
     "Countries": ["Turkey", "India", "Iran", "Egypt"],
     "Population": [90, 1400, 90, 100]})

 st.table(df)

 x = np.linspace(0, 2 * np.pi, 20)
 y = np.cos(x)

 df2 = pd.DataFrame({"x": x, "y": y})
 st.line_chart(df2, x="x", y="y")

 n = st.slider("Number of deliveries", min_value=1, max_value=200, value=10)
 is_blue = st.checkbox("Blue markers")
 color=(0,0,255) if is_blue else (255, 0, 0)

 if st.checkbox("Show Map"):
     df3 = pd.DataFrame(np.random.randn(n, 2) / [50, 50] + [52.5200, 13.4050],
     columns=["lat", "lon"])
   st.map(df3, color=color)

st.text_input ("Enter your name", key="name")
st.write(st.session_state["name"].title())


 with st.sidebar:
     options = st.selectbox("select number", [1, 2, 3, 4, 5])
    
     multiselect = st.multiselect("select numbers", [1, 2, 3, 4, 5])
     st.write(multiselect)
    
     slider = st.slider("range:", 0, 100)

 left, right = st.columns(2)

 with left:
     food = st.radio("food", ["pizza", "burger", "pasta", "doner"])

 with right:
     st.write(food)

 bar = st.progress(0, key="bar")

 if st.button("reset"):
         bar.progress(0)

for i in range(100):
    bar.progress(i)
    time.sleep(0.1)

text = ""
# This is my App