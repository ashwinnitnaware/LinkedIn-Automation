from config import GEMINI_API_KEY, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID
from fetcher import fetch_ai_topics
from generator import pick_best_topic, generate_post
from notifier import send_telegram_notification

def validate_config():
    missing = []
    if not GEMINI_API_KEY or "your_" in GEMINI_API_KEY:
        missing.append("GEMINI_API_KEY")
    if not TELEGRAM_BOT_TOKEN or "your_" in TELEGRAM_BOT_TOKEN:
        missing.append("TELEGRAM_BOT_TOKEN")
    if not TELEGRAM_CHAT_ID or "your_" in TELEGRAM_CHAT_ID:
        missing.append("TELEGRAM_CHAT_ID")
    if missing:
        raise ValueError(f"Missing or placeholder values in .env: {', '.join(missing)}")

validate_config()

print("Fetching AI news...")
topics = fetch_ai_topics()

if not topics:
    send_telegram_notification(None)
else:
    print(f"Found {len(topics)} topics. Picking best...")
    best_topic = pick_best_topic(topics)
    print(f"Selected: {best_topic['title']}")

    print("Generating post...")
    draft = generate_post(best_topic)

    print("Sending to Telegram...")
    send_telegram_notification(draft)
    print("Done!")
