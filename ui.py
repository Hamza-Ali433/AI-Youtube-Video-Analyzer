import streamlit as st
from youtube_video_analyzer import build_agent

# 1. Page Configuration
st.set_page_config(
    page_title="AI YouTube Video Analyzer",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 2. Custom CSS Injection for Modern Styling
st.markdown(
    """
    <style>
    /* Global Container Padding */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1100px;
    }
    
    /* Header Styling */
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #FF0000, #FF6B6B);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .sub-title {
        font-size: 1.1rem;
        color: #A0A0A0;
        margin-bottom: 2rem;
    }

    /* Output Section Cards */
    .stMarkdown div[data-testid="stMarkdownContainer"] > h2 {
        background: #1E1E2E;
        padding: 0.8rem 1.2rem;
        border-radius: 10px;
        border-left: 5px solid #FF0000;
        font-size: 1.4rem;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }

    /* Custom Button Style */
    div.stButton > button {
        width: 100%;
        background-color: #FF0000;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        padding: 0.6rem 1rem;
        border: none;
        transition: all 0.3s ease;
    }
    div.stButton > button:hover {
        background-color: #CC0000;
        color: white;
        border: none;
        transform: translateY(-2px);
    }
    </style>
""",
    unsafe_allow_html=True,
)

# 3. Sidebar Setup
with st.sidebar:
    st.image(
        "https://upload.wikimedia.org/wikipedia/commons/e/ef/YouTube_logo_2015.svg",
        width=180,
    )
    st.title("⚙️ Dashboard")
    st.markdown("---")
    st.markdown(
        """
    ### 💡 Quick Tips:
    * Paste any public YouTube video link.
    * Works with educational, tech reviews, and long-form content.
    * Uses **Groq LLM** & **Agno Framework** for rapid analysis.
    """
    )
    st.markdown("---")
    st.caption("Powered by Agno Agent Framework")

# 4. Agent Caching
@st.cache_resource
def get_agent():
    return build_agent()

agent = get_agent()

# 5. Main Header
st.markdown(
    '<div class="main-title">🎥 AI YouTube Video Analyzer</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="sub-title">Transform any YouTube video into structured notes, executive summaries, and key insights in seconds.</div>',
    unsafe_allow_html=True,
)

# 6. Input Section in a Clean Box
with st.container():
    col1, col2 = st.columns([3, 1])
    with col1:
        video_url = st.text_input(
            "Enter YouTube Video Link:",
            placeholder="https://www.youtube.com/watch?v=...",
            label_visibility="collapsed",
        )
    with col2:
        analyze_button = st.button("🚀 Analyze Video")

# 7. Analysis & Display Logic
if analyze_button:
    if not video_url:
        st.warning("⚠️ Please enter a valid YouTube URL first.")
    else:
        st.markdown("---")

        # Split into two columns: Video player on left, Results on right
        col_video, col_results = st.columns([1, 2])

        with col_video:
            st.subheader("📺 Video Preview")
            try:
                st.video(video_url)
            except Exception:
                st.info("Preview unavailable.")

        with col_results:
            st.subheader("📊 Analysis Breakdown")
            with st.spinner(
                "Analyzing video content, transcript, and metadata..."
            ):
                try:
                    response = agent.run(
                        f"Analyze this YouTube video: {video_url}"
                    )

                    # Wrap output inside an organized card box
                    with st.container():
                        st.markdown(response.content)

                except Exception as e:
                    st.error(f"❌ An error occurred during analysis: {e}")