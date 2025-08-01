from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import quote_plus
from urllib.parse import quote
import time

def fetch_top_results(query: str, max_results: int = 5) -> list:
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://www.bing.com/")
        page.fill('input[name="q"]', query)
        page.keyboard.press("Enter")
        page.wait_for_timeout(3000)

        anchors = page.query_selector_all('li.b_algo h2 a')
        for a in anchors[:max_results]:
            href = a.get_attribute('href')
            if href:
                results.append(href)

        browser.close()
    return results


def scrape_page(url: str) -> str:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            page.goto(url, timeout=15000)
            page.wait_for_load_state('networkidle', timeout=15000)
            time.sleep(1)
            html = page.content()
        except Exception as e:
            print(f"[Error] Scraping {url}: {e}")
            browser.close()
            return ""
        finally:
            browser.close()

    soup = BeautifulSoup(html, "html.parser")

    # Remove unwanted tags
    for tag in soup(["script", "style", "nav", "footer", "header", "aside", "form"]):
        tag.decompose()

    # Extract visible content
    data = []
    headings = soup.find_all(["h1", "h2", "h3"])
    paragraphs = soup.find_all("p")

    for heading in headings:
        title = heading.get_text(strip=True)
        desc = ""
        next_elem = heading.find_next_sibling()
        while next_elem:
            if next_elem.name == "p":
                desc = next_elem.get_text(strip=True)
                break
            next_elem = next_elem.find_next_sibling()
        if title and desc:
            data.append({"title": title, "description": desc})

    if not data and paragraphs:
        for i, p in enumerate(paragraphs[:5]):
            data.append({
                "title": f"Section {i+1}",
                "description": p.get_text(strip=True)
            })

    # Convert to plain text string
    text = ""
    for section in data:
        text += f"{section['title']}\n{section['description']}\n\n"
    return text.strip()
