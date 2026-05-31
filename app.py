import streamlit as st

st.title("LCG 의사난수 생성기")

seed = st.number_input("시드", value=1)
a = st.number_input("a", value=7)
b = st.number_input("b", value=11)
m = st.number_input("m", value=100)

if st.button("계산"):
    x = (a * seed + b) % m
    st.write("생성된 난수:", x)