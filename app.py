import os
import streamlit as st
import pyttsx3
import util

st.title("Open Speech")
st.write("Text To Speech App")
st.subheader("Convert your texts , pdfs, docs and written documents to audios")



st.sidebar.header("Voice Setting")
speed = st.sidebar.slider(label="Speech Rate",min_value=10,max_value=300,value=150,step=10)
volume = st.sidebar.slider(label="Volume",min_value=0.1,max_value=1.0,value=0.7,step=0.1)
with st.form("Enter Input", border=False):
    user_texts = st.text_area(label="Enter the text you want to convert",height="content")
    uploaded_file = st.file_uploader(label="Add file",label_visibility="hidden",type=["PDF","TXT","DOCX","DOC"])
    submit_button = st.form_submit_button("->")

    if submit_button is True:
        try:
            util.user_text_convert(user_texts,"audio.mp3",speed,volume)
        except AssertionError:
            try:
                util.file_to_convert(uploaded_file,"audio.mp3",speed,volume)
            except AttributeError:
                st.write("upload a file to convert ")
        except AttributeError:
            st.write("Enter text or upload a file to convert")
        else:
            st.write("Text Converted")
st.audio("audio.mp3",format="audio/wav")
        







