import streamlit as st
st.title("Hello welcome to my first app whith streamlit")
name = st.text_input("What is your name")
if name:
  st.write("Welcome",name,"enjoy the balloons")
  st.balloons()
