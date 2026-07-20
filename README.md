# 🎥 AI YouTube Video Analyzer

An AI-powered YouTube video analyzer built with **Agno**, **Groq**, and **Streamlit**. Simply paste a public YouTube video URL and receive a structured summary, key insights, chapter breakdown, and important concepts discussed in the video.

The application uses Agno's YouTube tools to extract video information and presents the analysis in a clean, easy-to-read interface.

---

## Features

- 📺 Analyze any public YouTube video
- 📝 Generate concise executive summaries
- ⏱️ Create chapter-wise breakdowns
- 💡 Extract key insights and takeaways
- 🔍 Identify important tools, technologies, and concepts
- 🎨 Modern Streamlit interface with video preview
- ⚡ Powered by Groq LLMs for fast responses

---

## Demo

1. Paste a public YouTube video URL.
2. Click **Analyze Video**.
3. View the video alongside a structured AI-generated analysis.

---

## Project Structure

```
.
├── ui.py                        # Streamlit frontend
├── youtube_video_analyzer.py    # Agno agent configuration
├── .env                         # Environment variables
└── README.md
```

---

## Tech Stack

- Python
- Streamlit
- Agno Framework
- Groq
- YouTube Tools
- python-dotenv

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/youtube-video-analyzer.git

cd youtube-video-analyzer
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key
```

---

## Running the Application

Start the Streamlit app:

```bash
streamlit run ui.py
```

Open your browser and navigate to:

```
http://localhost:8501
```

---

## Example Output

For each video, the application generates:

- 🎥 Video Overview
- 📝 Executive Summary
- ⏱️ Chapter-wise Breakdown
- 💡 Key Insights
- 🔧 Important Tools & Concepts

If a transcript is available, the analysis includes timestamped sections. Otherwise, the application generates a structured summary using available metadata.

---

wledgements

Built using:

- Agno Framework
- Groq
- Streamlit
