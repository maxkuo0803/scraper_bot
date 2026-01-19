import asyncio
from typing import Set, List
from urllib.parse import urlparse, urljoin
from playwright.async_api import async_playwright, Page, BrowserContext

from processor import process_html
from utils import save_content

class Crawler:
    def __init__(self, start_url: str, max_depth: int = 2, output_dir: str = "output", on_log=None, on_progress=None):
        self.start_url = start_url
        self.max_depth = max_depth
        self.output_dir = output_dir
        self.visited: Set[str] = set()
        self.domain = urlparse(start_url).netloc
        self.base_url = f"{urlparse(start_url).scheme}://{self.domain}"
        self.on_log = on_log
        self.on_progress = on_progress

    def log(self, message: str):
        print(message)
        if self.on_log:
            self.on_log(message)

    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context()
            try:
                await self.crawl(context, self.start_url, 0)
            finally:
                await browser.close()

    async def crawl(self, context: BrowserContext, url: str, depth: int):
        if depth > self.max_depth or url in self.visited:
            return

        self.visited.add(url)
        self.log(f"Crawling: {url} (Depth: {depth})")
        if self.on_progress:
            self.on_progress(url)

        page = await context.new_page()
        try:
            await page.goto(url, wait_until="networkidle", timeout=60000)
            
            # Basic scrolling to trigger lazy loading
            await self.scroll_to_bottom(page)
            
            content = await page.content()
            markdown = process_html(content)
            save_content(markdown, url, self.output_dir)

            if depth < self.max_depth:
                links = await self.extract_links(page)
                tasks = []
                for link in links:
                    if link not in self.visited:
                         # Sequential crawling to be polite or parallel? 
                         # For now, let's do sequential to avoid overwhelming the target and simpler logic
                         await self.crawl(context, link, depth + 1)
        except Exception as e:
            self.log(f"Error crawling {url}: {e}")
        finally:
            await page.close()

    async def scroll_to_bottom(self, page: Page):
        await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        await page.wait_for_timeout(2000) # Wait for content to load

    async def extract_links(self, page: Page) -> List[str]:
        links = await page.evaluate('''() => {
            return Array.from(document.querySelectorAll('a[href]'))
                .map(a => a.href)
        }''')
        
        valid_links = []
        for link in links:
            # Normalize and check domain
            parsed = urlparse(link)
            if parsed.netloc == self.domain:
                 # Remove fragment to avoid duplicates like url#section
                 clean_link = link.split('#')[0]
                 valid_links.append(clean_link)
        
        return list(set(valid_links))
