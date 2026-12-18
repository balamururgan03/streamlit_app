import streamlit as st
from streamlit_option_menu import option_menu


st.title("title")

st.sidebar.header("sidebar")


with st.sidebar:
    data=option_menu(
        menu_title="main menus",
        options=["Home","dataset","report"],
        icons=["0-circle","1-circle","2-circle"]

    )
if data== "Home":
    st.header("welcome")
    name=st.text_input("enter name:")
    st.write("welcome you :",name)
        
elif data== "dataset":
    st.text_input("enter your name")
    st.number_input("enter your age")
    st.radio("select gender",["male","female","trans"])
    st.selectbox("enter your city",["mdu","pmk","rmd","che","cmb"])
    st.multiselect("enter skills:",options=["java","python","c","c++","html"])
    st.file_uploader("upload resume")

elif data=="report":
    st.write("you want to download report ")
    st.header("clikc download")
    button=st.button("Download")
    st.write ("successfully downloaded")
