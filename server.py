import streamlit as st
import asyncio
import os
import shutil
import subprocess
from crawler import Crawler

# Ensure Playwright browsers are installed
@st.cache_resource
def install_browsers():
    print("Installing Playwright browsers...")
    subprocess.run(["playwright", "install", "chromium"])

install_browsers()

# Page Config
st.set_page_config(
    page_title="Web Scraper Bot",
    page_icon="🕷️",
    layout="wide"
)

# Custom CSS for modern look
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        background-color: #FF4B4B;
        color: white;
    }
    .stTextInput>div>div>input {
        background-color: #f0f2f6;
    }
</style>
""", unsafe_allow_html=True)

st.title("🕷️ Web Scraper Bot")
st.markdown("Enter a website URL to crawl its content and download it as Markdown.")

# Sidebar Controls
with st.sidebar:
    st.header("Settings")
    url = st.text_input("Target URL", "http://quotes.toscrape.com/js")
    depth = st.slider("Crawl Depth", min_value=0, max_value=3, value=1)
    output_dir = "download_output"
    
    start_btn = st.button("Start Crawling", type="primary")

# Main Content Area
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Live Logs")
    log_container = st.empty()
    logs = []

    def on_log(message):
        logs.append(message)
        # Keep only last 10 logs to avoid UI freezing
        display_logs = logs[-10:]
        log_text = "\n".join(display_logs)
        log_container.code(log_text, language="text")

with col2:
    st.subheader("Progress")
    progress_bar = st.progress(0)
    status_text = st.empty()
    unique_urls = set()

    def on_progress(url):
        unique_urls.add(url)
        count = len(unique_urls)
        status_text.metric("Pages Scraped", count)
        # Indeterminate progress or simple animation
        progress_bar.progress((count % 100) / 100)

async def run_crawler():
    # Clean previous output
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    pass
    
    crawler = Crawler(
        start_url=url, 
        max_depth=depth, 
        output_dir=output_dir,
        on_log=on_log,
        on_progress=on_progress
    )
    await crawler.run()

if start_btn:
    if not url:
        st.error("Please enter a valid URL.")
    else:
        with st.spinner("Initializing Crawler..."):
            try:
                # Run async crawler in new event loop
                asyncio.run(run_crawler())
                st.success("Crawling Complete!")
                
                # Create Zip
                shutil.make_archive("scraped_data", 'zip', output_dir)
                
                with open("scraped_data.zip", "rb") as fp:
                    st.download_button(
                        label="Download Results (ZIP)",
                        data=fp,
                        file_name="scraped_data.zip",
                        mime="application/zip"
                    )
            except Exception as e:
                st.error(f"An error occurred: {e}")
