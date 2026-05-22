import requests
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

TELEGRAM_API = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"

def _escape_markdown(text):
    special = r'\_*[]()~`>#+-=|{}.!'
    return "".join(f"\\{c}" if c in special else c for c in text)

def send_message(text, parse_mode="MarkdownV2"):
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": text,
        "parse_mode": parse_mode,
    }
    response = requests.post(f"{TELEGRAM_API}/sendMessage", json=payload)
    if not response.ok:
        # fallback: send as plain text if markdown fails
        payload["parse_mode"] = None
        requests.post(f"{TELEGRAM_API}/sendMessage", json=payload)

def send_telegram_notification(draft):
    if not draft:
        send_message("No AI topics found today\\. Try again later\\.", parse_mode="MarkdownV2")
        return

    source = _escape_markdown(draft["source"])
    topic = _escape_markdown(draft["topic"])
    post = _escape_markdown(draft["post"])

    header = f"*Today's LinkedIn Post Draft*\n\n📌 *Source:* {source}\n📝 *Topic:* {topic}\n\n"
    body = post
    footer = "\n\n_Review the draft above and post it to LinkedIn when ready\\._"

    message = header + body + footer

    # Telegram has a 4096 char limit
    if len(message) > 4090:
        message = message[:4087] + "\\.\\.\\."

    send_message(message)
