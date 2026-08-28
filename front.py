import streamlit as st
import requests


st.markdown("""
<style>

.stApp {
    background-color: #0e0f14;
}

.block-container {
    max-width: 850px;
    padding-top: 40px;
}

h1 {
    color: white;
    font-size: 42px !important;
    font-weight: 700;
}

p, label, .stMarkdown {
    color: white !important;
}

div[data-testid="stFileUploader"] {
    background-color: #272832;
    border-radius: 12px;
    padding: 10px;
}

.stButton > button {
    background-color: #ff4b4b;
    color: white;
    border: none;
    border-radius: 10px;
    font-size: 17px;
    font-weight: 600;
    padding: 10px 25px;
}

.stButton > button:hover {
    background-color: #ff3333;
    color: white;
}

</style>
""", unsafe_allow_html=True)



st.title("🎤 RAVDESS Emotional Speech Audio")

url_backend = "http://127.0.0.1:8000/predict/"

st.write("Select an audio source:")


source = st.radio(
    "",
    ["Upload the file", "Record a voice message"],
    label_visibility="collapsed"
)

audio = None


if source == "Upload the file":

    st.write("Select a file")

    audio = st.file_uploader(
        "",
        type=["wav", "mp3"]
    )


else:

    st.write("Record audio.")

    audio = st.audio_input("🎙️ Record")


if audio is not None:

    st.audio(audio)

    if st.button("🔎 Recognize"):

        try:

            answer = requests.post(
                url=url_backend,
                files={
                    "file": (
                        "audio.wav",
                        audio.getvalue(),
                        "audio/wav"
                    )
                }
            )

            if answer.status_code == 200:
                result = answer.json()

                st.success(result[0])

            else:

                st.error(f"Error: {answer.text}")

        except Exception as e:

            st.error(f"Connection error: {e}")