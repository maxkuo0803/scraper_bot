# 🕷️ Web Scraper Bot

A powerful, user-friendly web scraper built with **Python**, **Playwright**, and **Streamlit**.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Playwright](https://img.shields.io/badge/Playwright-Enabled-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red.svg)

## 🚀 Features

*   **JavaScript Support**: Handles dynamic content and lazy loading using Playwright.
*   **Recursive Crawling**: Automatically discovers links within the same domain.
*   **Smart Conversion**: Converts HTML content into clean, readable **Markdown**.
*   **User-Friendly UI**: Includes a modern **Streamlit** web interface for easy operation.
*   **Markdown Output**: Saves pages as `.txt` files formatted in Markdown.

## 🛠️ Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/scraper-bot.git
    cd scraper-bot
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Install Browser Binaries:**
    ```bash
    playwright install chromium
    ```

## 📖 Usage

### Option 1: Web Interface (Recommended)

Start the user-friendly web app:

```bash
streamlit run server.py
```

Open your browser at `http://localhost:8501`.

1.  Enter the **Target URL**.
2.  Adjust the **Crawl Depth**.
3.  Click **Start Crawling**.
4.  Download the results as a ZIP file.

### Option 2: Command Line Interface (CLI)

Run the scraper directly from the terminal:

```bash
python main.py <URL> --depth <DEPTH> --output-dir <OUTPUT_DIR>
```

**Example:**
```bash
python main.py http://quotes.toscrape.com/js --depth 2 --output-dir my_data
```

## ☁️ Deployment (Streamlit Community Cloud)

Since this app uses Python and Playwright, it **cannot** be hosted on GitHub Pages (which is for static sites). The best free option is **Streamlit Community Cloud**.

1.  **Push to GitHub**: Ensure your project is in a public GitHub repository.
2.  **Sign up/Login**: Go to [share.streamlit.io](https://share.streamlit.io/) and connect your GitHub account.
3.  **New App**: Click "New App".
4.  **Select Repository**: Choose your `scraper-bot` repo, branch (`main`), and file (`server.py`).
5.  **Deploy!**: Click "Deploy".

> **Note**: The repository includes a `packages.txt` file which tells Streamlit Cloud to install necessary system dependencies for Playwright.

## 🏗️ Architecture

*   **`crawler.py`**: Core logic using `async_playwright` for browsing.
*   **`processor.py`**: Handles HTML parsing and Markdown conversion using `markdownify` and `beautifulsoup4`.
*   **`server.py`**: Streamlit application for the web UI.
*   **`main.py`**: CLI entry point using `typer`.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.
