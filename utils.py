import re
import os
from urllib.parse import urlparse

def sanitize_filename(url: str) -> str:
    """
    Converts a URL into a safe filename.
    Removes protocol, replaces special chars with underscores.
    """
    parsed = urlparse(url)
    path = parsed.netloc + parsed.path
    # Replace non-alphanumeric characters with underscores
    safe_path = re.sub(r'[^a-zA-Z0-9]', '_', path)
    # Remove leading/trailing underscores and limit length
    safe_path = safe_path.strip('_')[:100]
    if not safe_path:
        return "index"
    return safe_path

def save_content(content: str, url: str, output_dir: str):
    """
    Saves the content to a .txt file in the output directory.
    """
    filename = sanitize_filename(url) + ".txt"
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(f"Source: {url}\n\n")
        f.write(content)
    
    return filepath
