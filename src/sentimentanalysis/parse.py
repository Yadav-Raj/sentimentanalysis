from bs4 import BeautifulSoup
from readability import Document
import re
from datetime import datetime
def extract_main_text(html: str) -> str:
    doc = Document(html); soup = BeautifulSoup(doc.summary(), "lxml")
    for t in soup(["script","style","noscript"]): t.decompose()
    text = soup.get_text("\n"); text = re.sub(r"\n\s*\n+", "\n\n", text).strip()
    return text
def try_extract_date(html: str):
    m = re.search(r"(20\d{2}-\d{2}-\d{2})", html)
    if not m: return None
    try: return datetime.fromisoformat(m.group(1))
    except: return None
