# LinkedIn AI Post Bot

> Most people spend 30 minutes writing one LinkedIn post. I spent 15 minutes once — and now it writes itself.

Automatically fetches the latest trending AI news every day, picks the most viral topic, writes a LinkedIn post using Gemini AI, and sends it to your Telegram for review — all for free.

---

## What It Does

- Fetches top 5 latest AI news (no politics, no religion — pure AI updates)
- Picks the 1 most trending/viral topic using Gemini AI
- Writes a ready-to-post LinkedIn draft
- Sends it to your Telegram every morning at 8:00 AM
- You review it on Telegram and post to LinkedIn yourself

---

## Step 1 — Get Your API Keys

### Gemini API Key (Free)
1. Go to [aistudio.google.com](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click **Create API Key**
4. Copy the key — looks like: `AIzaSy...`

### Telegram Bot Token
1. Open Telegram → search **@BotFather**
2. Send `/newbot`
3. Give it a name (e.g. `My LinkedIn Bot`) and a username (e.g. `mylinkedin_bot`)
4. BotFather will reply with a token — looks like: `123456789:ABCdef...`
5. Copy it

### Telegram Chat ID
1. Search your new bot on Telegram and press **Start**
2. Send it any message (e.g. `hello`)
3. Open this URL in your browser (replace with your token):
   ```
   https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates
   ```
4. Look for `"chat":{"id": 123456789}` — copy that number

---

## Step 2 — Download the Code

Download or clone this repository:
```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/linkedin-ai-bot.git
```

---

## Step 3 — Add Your API Keys

Open the `.env` file and replace the placeholders with your real keys:

```
GEMINI_API_KEY=your_gemini_api_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
TELEGRAM_CHAT_ID=your_telegram_chat_id_here
```

---

## Step 4 — Deploy on PythonAnywhere (Free Hosting)

### 4.1 Create a Free Account
Go to [pythonanywhere.com](https://www.pythonanywhere.com) and sign up for the free **Beginner** plan.

### 4.2 Upload Your Files
1. Go to the **Files** tab
2. Click **Upload a file**
3. Upload the zip file of this project (all files)
4. Go to **Consoles** tab → open a **Bash console**
5. Run:
   ```bash
   unzip linkedin_bot.zip
   ```

### 4.3 Install Dependencies
In the same Bash console run:
```bash
pip install --user google-genai httpx requests schedule python-dotenv
```

### 4.4 Test It Once
```bash
python run_once.py
```
You should receive a Telegram message with today's LinkedIn draft.

### 4.5 Schedule Daily at 8:00 AM
1. Go to the **Tasks** tab on PythonAnywhere
2. Under **Scheduled tasks**, set the time to `08:00`
3. Enter this command (replace with your username):
   ```
   python /home/YOUR_PYTHONANYWHERE_USERNAME/run_once.py
   ```
4. Click **Create**

---

## Done!

Every morning at 8:00 AM you will receive a Telegram message with a ready-to-post LinkedIn draft about the latest trending AI news. Review it, copy it, post it to LinkedIn.

---

## Files Overview

| File | Purpose |
|---|---|
| `run_once.py` | Main script — PythonAnywhere runs this daily |
| `fetcher.py` | Fetches latest AI news from Google News |
| `generator.py` | Picks best topic and writes LinkedIn post using Gemini |
| `notifier.py` | Sends the draft to Telegram |
| `config.py` | Loads API keys from `.env` |
| `.env` | Your API keys (never share this file) |

---

## Important

- Never share your `.env` file or push it to GitHub
- The `.gitignore` file already excludes it automatically
- Free PythonAnywhere account allows 1 scheduled task per day — perfect for this use case

---

## Instagram Reel Script (1 Minute)

**[0:00-0:05] — HOOK**
> "Most people spend 30 minutes writing one LinkedIn post. I spent 15 minutes once — and now it writes itself."

**[0:05-0:15] — THE PROBLEM**
> "Every day I had to scroll through news, pick a topic, write a post... it was taking 30-40 minutes. So I automated the whole thing for free."

**[0:15-0:30] — SHOW WHAT IT DOES**
> "Every morning at 8 AM, this bot automatically finds the most trending AI news, picks the best topic, writes a ready-to-post LinkedIn draft, and sends it straight to my Telegram. I just review it and hit post. Done."

**[0:30-0:45] — HOW IT WORKS**
> "It uses Google News for real-time AI updates, Gemini AI to write the post, and runs 24/7 for free on PythonAnywhere. No server. No monthly cost. Nothing."

**[0:45-0:55] — THE OFFER**
> "I've open-sourced the entire code on GitHub. Step-by-step setup guide is in the README — you can have this running in under 15 minutes."

**[0:55-1:00] — CTA**
> "GitHub link is in my bio. Follow for more AI automation builds."
