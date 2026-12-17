import streamlit as st

st.title("test de tire")
st.header("test de en tete")

#st.whrite("entrez votre texte")

st.slider_value = st.slider("cursor:", 0, 100, 50)
st.write("slider value:", st.slider_value)
