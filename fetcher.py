import httpx
import xml.etree.ElementTree as ET
import re
from concurrent.futures import ThreadPoolExecutor, as_completed

GOOGLE_NEWS_FEEDS = [
    "https://news.google.com/rss/search?q=AI+new+features+product+launch+2025&hl=en-US&gl=US&ceid=US:en",
    "https://news.google.com/rss/search?q=OpenAI+OR+Anthropic+OR+Google+Gemini+OR+Meta+AI+update+2025&hl=en-US&gl=US&ceid=US:en",
    "https://news.google.com/rss/search?q=AI+tools+trending+LLM+release+2025&hl=en-US&gl=US&ceid=US:en",
]

AI_KEYWORDS = [
    "ai", "llm", "gpt", "chatgpt", "gemini", "claude", "copilot", "mistral", "llama",
    "openai", "anthropic", "google deepmind", "meta ai", "nvidia", "hugging face",
    "machine learning", "deep learning", "neural network", "generative ai",
    "artificial intelligence", "large language model", "diffusion model",
    "ai agent", "multimodal", "fine-tuning", "ai feature", "ai update", "ai release",
    "ai tool", "ai model", "ai assistant", "ai chatbot", "stable diffusion", "midjourney",
    "sora", "grok", "perplexity", "cursor", "ai coding"
]

BLOCK_KEYWORDS = [
    "trump", "biden", "democrat", "republican", "election", "congress", "senate",
    "political", "politics", "religion", "church", "mosque", "temple", "god", "prayer",
    "war", "military", "weapon", "gun", "abortion", "immigration", "climate policy",
    "tax", "legislation", "lawsuit", "crime", "murder", "shooting", "protest",
    "stock market", "crypto", "bitcoin", "ethereum", "nft"
]

def _is_relevant(title, desc):
    combined = (title + " " + desc).lower()
    if any(bad in combined for bad in BLOCK_KEYWORDS):
        return False
    return any(kw in combined for kw in AI_KEYWORDS)

def _fetch_feed(feed_url):
    topics = []
    try:
        response = httpx.get(feed_url, timeout=10, follow_redirects=True)
        root = ET.fromstring(response.text)
        for item in root.findall(".//item"):
            title_el = item.find("title")
            desc_el = item.find("description")
            source_el = item.find("source")
            pub_date_el = item.find("pubDate")

            title = title_el.text.strip() if title_el is not None else ""
            desc = desc_el.text.strip() if desc_el is not None else title
            source = source_el.text.strip() if source_el is not None else "Google News"
            pub_date = pub_date_el.text.strip() if pub_date_el is not None else ""

            desc = re.sub(r"<[^>]+>", "", desc).strip()

            if title and _is_relevant(title, desc):
                topics.append({
                    "title": title,
                    "summary": desc[:300],
                    "source": source,
                    "pub_date": pub_date
                })
    except Exception as e:
        print(f"Feed failed ({feed_url}): {e}")
    return topics

def fetch_ai_topics():
    print("Fetching AI news...")
    seen_titles = set()
    all_topics = []

    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(_fetch_feed, url) for url in GOOGLE_NEWS_FEEDS]
        for future in as_completed(futures):
            for t in future.result():
                if t["title"] not in seen_titles:
                    seen_titles.add(t["title"])
                    all_topics.append(t)

    # return top 5 most recent (feeds are already sorted newest first)
    return all_topics[:5]
