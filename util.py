import pyttsx3
import os
import streamlit as st
#import gTTs


#engine.setProperty('volume', 0.4)  # Volume 0-1
#engine.setProperty('voice', 'english+f3')  # Change voice

# Function to convert user text to speech
def user_text_convert(user_text,file_path,speed,volume):
    engine = pyttsx3.init()
    engine.setProperty('rate', speed)  # Speed percent (can go over 100)
    engine.setProperty('volume', volume)  # Volume 0-1
    engine.save_to_file(user_text,filename=file_path)
    engine.runAndWait()
    engine.stop()
    return file_path

# Function to convert uploaded file content to speech
def file_to_convert(opened_file,file_path,speed,volume):
    file_string = opened_file.read().decode("utf-8")
    #st.write(file_string)
    engine = pyttsx3.init()
    engine.setProperty('rate',speed)  # Speed percent (can go over 100)
    engine.setProperty('volume', volume)  # Volume 0-1
    engine.save_to_file(file_string,filename=file_path)
    engine.runAndWait()
    engine.stop()
    return file_path

# Function to clean up old audio files 
# although not used in app.py, could be useful for managing files
def cleanup_old_audio():
    if "last_audio_file" in st.session_state:
        old_file = st.session_state["last_audio_file"]
        if os.path.exists(old_file):
            try:
                os.remove(old_file)
            except Exception:
                pass

def main():
    users = "hello beautiful world"
    user_text_convert(users,"user.mp3")


if __name__ == "__main__":
    main()

