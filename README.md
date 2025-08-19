# YouTube Video Summarizer

## Project Description

YouTube Video Summarizer is a web application that allows users to extract transcripts from YouTube videos and generate concise, AI-powered summaries in various formats. Built with Streamlit, LangChain, and OpenAI, this tool is designed to help users quickly understand the content of any YouTube video without watching the entire video.

### Key Features

- **Transcript Extraction:** Automatically fetches the transcript from any public YouTube video URL.
- **AI Summarization:** Summarizes the transcript using OpenAI's language models via LangChain, supporting bullet points, paragraph, and Q&A formats.
- **User-Friendly Interface:** Simple and intuitive web interface built with Streamlit.
- **Comprehensive Testing:** Includes a robust suite of unit and integration tests for reliability.

### How It Works

1. Enter a YouTube video URL.
2. Choose your preferred summary format (bullet, paragraph, or Q&A).
3. Click "Summarize" to fetch the transcript and generate a summary.

### Technologies Used

- **Python 3.12**
- **Streamlit** for the web UI
- **LangChain** and **OpenAI** for AI-powered summarization
- **youtube-transcript-api** for transcript extraction
- **pytest** and **unittest** for testing

### Getting Started

1. Clone the repository and install dependencies from `requirements.txt`.
2. Set your OpenAI API key in a `.env` file as `OPENAI_API_KEY=your-key`.
3. Run the app with `streamlit run app.py`.

### License

MIT License

---

For more details, see the `TESTING.md` file for test coverage and instructions.
