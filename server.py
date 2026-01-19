import streamlit as st
import asyncio
import os
import shutil
import subprocess
from crawler import Crawler

# Ensure Playwright browsers are installed
@st.cache_resource
def install_browsers():
    # Quietly install browsers if needed
    subprocess.run(["playwright", "install", "chromium"], capture_output=True)

install_browsers()

# Page Config
st.set_page_config(
    page_title="Web Scraper Bot",
    page_icon="🕷️",
    layout="centered", # Centered layout matches the card design
    initial_sidebar_state="collapsed"
)

# --- Custom CSS for "Premium Dark" Look ---
st.markdown("""
<style>
    /* Global Background */
    .stApp {
        background-color: #050505;
        color: #FFFFFF;
    }
    
    /* Stepper Styling */
    .stepper {
        display: flex;
        justify-content: center;
        margin-bottom: 30px;
        color: #555;
        font-size: 0.9rem;
    }
    .stepper span {
        margin: 0 15px;
    }
    .stepper .active {
        color: #4A90E2;
        font-weight: 600;
        text-shadow: 0 0 10px rgba(74, 144, 226, 0.5);
    }
    
    /* Card Container Styling */
    .main-card {
        background: #111111;
        border: 1px solid #222;
        border-radius: 20px;
        padding: 40px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.5);
    }
    
    /* Input Fields */
    .stTextInput > div > div > input {
        background-color: #1A1A1A;
        color: white;
        border: 1px solid #333;
        border-radius: 10px;
        height: 50px;
        line-height: 50px; /* Vertically center text */
        padding-left: 15px;
    }
    .stTextInput > div > div > input:focus {
        border-color: #4A90E2;
        box-shadow: 0 0 10px rgba(74, 144, 226, 0.2);
    }
    
    /* Sliders */
    .stSlider > div > div > div > div {
        background-color: #4A90E2;
    }
    
    /* Primary Button (Blue Gradient) */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #2b5876 0%, #4e4376 100%); 
        background-color: #4A90E2; /* Fallback */
        color: white;
        border: none;
        border-radius: 12px;
        height: 55px;
        font-size: 16px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(74, 144, 226, 0.3);
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(74, 144, 226, 0.5);
    }
    
    /* Logs Area */
    .log-container {
        background-color: #0a0a0a;
        border-radius: 10px;
        padding: 15px;
        font-family: 'Courier New', monospace;
        font-size: 0.8rem;
        color: #00ff00;
        height: 200px;
        overflow-y: auto;
        border: 1px solid #222;
        margin-top: 20px;
    }
    
    /* Hide Default Header/Footer */
    header {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --- State Management ---
if 'logs' not in st.session_state:
    st.session_state.logs = []
if 'crawling' not in st.session_state:
    st.session_state.crawling = False
if 'urls_found' not in st.session_state:
    st.session_state.urls_found = set()

# --- Callbacks ---
def on_log(message):
    st.session_state.logs.append(message)

def on_progress(url):
    st.session_state.urls_found.add(url)

async def run_crawler_task(url, depth, output_dir):
    # Clean previous output
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    
    crawler = Crawler(
        start_url=url, 
        max_depth=depth, 
        output_dir=output_dir,
        on_log=on_log,
        on_progress=on_progress
    )
    await crawler.run()
    st.session_state.crawling = False

# --- UI Layout ---

# 1. Stepper Header
st.markdown("""
<div class="stepper">
    <span class="active">1 Configure</span>
    <span>2 Crawling</span>
    <span>3 Download</span>
</div>
""", unsafe_allow_html=True)

# 2. Main Card
with st.container():
    st.markdown('<div class="main-card">', unsafe_allow_html=True)
    
    st.markdown("### 🕸️ Scraper Bot")
    st.markdown("<p style='color: #888; margin-bottom: 2rem;'>Enter a URL to extract content into Markdown.</p>", unsafe_allow_html=True)

    url_input = st.text_input("Target URL", "http://quotes.toscrape.com/js", placeholder="https://example.com")
    
    col_d1, col_d2 = st.columns([3, 1])
    with col_d1:
        st.markdown("<br>", unsafe_allow_html=True) # Spacer
        st.caption("Lower depth is faster. Depth 0 = Single Page.")
    with col_d2:
        depth_input = st.slider("Depth", 0, 3, 1)

    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("Start Extraction", type="primary", disabled=st.session_state.crawling):
        st.session_state.crawling = True
        st.session_state.logs = []
        st.session_state.urls_found = set()
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# 3. Execution Logic & Progress Area
output_dir = "download_output"

if st.session_state.crawling:
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Live Progress Display
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.info(f"🔍 Crawling: {url_input}")
        
    with col2:
        st.metric("Pages Found", len(st.session_state.urls_found))

    # Logs Box
    log_placeholder = st.empty()
    log_placeholder.code("\n".join(st.session_state.logs[-10:]), language="bash") # Initial logs

    # Run the crawler
    try:
        asyncio.run(run_crawler_task(url_input, depth_input, output_dir))
        
        # Success State
        st.success("✨ Extraction Complete!")
        
        # ZIP Creation
        shutil.make_archive("scraped_data", 'zip', output_dir)
        with open("scraped_data.zip", "rb") as fp:
            st.download_button(
                label="Download Results (ZIP)",
                data=fp,
                file_name="scraped_data.zip",
                mime="application/zip"
            )
            
    except Exception as e:
        st.error(f"Error: {e}")
        st.session_state.crawling = False
