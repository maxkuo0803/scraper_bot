import asyncio
import typer
from crawler import Crawler

app = typer.Typer()

@app.command()
def main(
    url: str = typer.Argument(..., help="The URL to start crawling from."),
    output_dir: str = typer.Option("output", "--output-dir", "-o", help="Directory to save scraped files."),
    depth: int = typer.Option(2, "--depth", "-d", help="Recursive crawling depth.")
):
    """
    Crawls a website starting from URL and saves content as Markdown.
    """
    print(f"Starting crawler on {url}")
    print(f"Output directory: {output_dir}")
    print(f"Max depth: {depth}")
    
    crawler = Crawler(start_url=url, max_depth=depth, output_dir=output_dir)
    asyncio.run(crawler.run())
    
    print("Crawling complete!")

if __name__ == "__main__":
    app()
