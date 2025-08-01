import sys
from core.classify import classify_query
from core.embeddings import (
    get_embedding, load_index, save_index,
    load_metadata, save_metadata, search_query
)
from core.summarize import summarize_content
from scraper.browser import fetch_top_results, scrape_page
from core.storage import save_response, load_cache

def main():
    if len(sys.argv) < 2:
        print("Usage: python agent.py <your query>")
        return

    query = " ".join(sys.argv[1:]).strip()
    print(f"> Query: {query}")

    #Classifying
    if not classify_query(query):
        print("❌ This is not a valid query for web search.")
        return

    #Loading vector DB and check similarity
    vector = get_embedding(query)
    index = load_index()
    metadata = load_metadata()

    if index.ntotal > 0:
        I, D = search_query(index, vector)
        similar_query = list(metadata.keys())[I[0]]
        if D[0] < 0.3:
            print(f"✅ Found similar query: {similar_query}")
            cache = load_cache()
            print("\n🔎 Result:\n", cache[similar_query])
            return

    #Searching & Scraping
    print("🔍 Searching the web...")
    urls = fetch_top_results(query)
    print("Fetched URLs:", urls)
    full_text = ""
    for url in urls:
        page_text = scrape_page(url)
        full_text += page_text + "\n"


    # Summarize
    print("✂️ Summarizing content...")
    summary = summarize_content(query, full_text)

    if not summary or summary.strip() == "":
        summary = "[{}]".format(", ".join(urls))

    print("\n🔎 Result:\n", summary)

    #storing in vector DB
    index.add(vector.reshape(1, -1))
    metadata[query] = query
    save_metadata(metadata)
    save_index(index)
    save_response(query, summary)

if __name__ == "__main__":
    main()
