from markdownify import markdownify as md
from bs4 import BeautifulSoup

def process_html(html_content: str) -> str:
    """
    Cleans up HTML and converts it to Markdown.
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Remove unwanted tags
    for tag in soup(['script', 'style', 'nav', 'footer', 'iframe', 'noscript']):
        tag.decompose()
        
    cleaned_html = str(soup)
    
    # Convert to Markdown
    markdown_content = md(cleaned_html, heading_style="ATX", strip=['a', 'img'])
    
    # Post-processing to clean up excessive newlines
    lines = markdown_content.splitlines()
    cleaned_lines = [line.strip() for line in lines if line.strip()]
    return '\n\n'.join(cleaned_lines)
