import streamlit as st
from transcript import get_transcript
from summarizer import summarize_text

st.set_page_config(page_title="YouTube Summarizer", layout="centered")
st.title("🎬 YouTube Video Summarizer")

url = st.text_input("Enter YouTube URL")
style = st.selectbox("Choose summary format", ["bullet", "paragraph", "qa"])

if st.button("Summarize"):
    with st.spinner("Fetching transcript..."):
        transcript = get_transcript(url)
    if "Error" in transcript or "Invalid" in transcript:
        st.error(transcript)
    else:
        with st.spinner("Summarizing..."):
            summary = summarize_text(transcript, style)
            st.subheader("Summary")
            st.write(summary)
        #  st.write(transcript)