import re
from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)
MODEL = "gemini-2.5-flash"

POST_PROMPT = """
You are a LinkedIn content creator who writes viral posts about AI and technology.

Write a LinkedIn post based on this AI news:
Title: {title}
Summary: {summary}
Source: {source}

Guidelines:
- Start with a bold hook that stops the scroll (first line is everything)
- 150-200 words max
- Short punchy paragraphs (1-2 lines each)
- Focus on WHY this matters to professionals, not just what it is
- Add 3-5 hashtags at the end
- End with a question that sparks comments
- First person, conversational tone
- NO generic openers like "In today's world" or "Game changer"

Write only the post. Nothing else.
"""

PICK_PROMPT = """You are a viral LinkedIn content strategist.

Below are {count} AI news headlines from today. Pick the ONE most likely to go viral on LinkedIn —
consider: trending topic, broad professional interest, surprising or exciting angle, latest release or feature.

Headlines:
{headlines}

Reply with ONLY the number of the best headline (e.g. 2). No explanation.
"""

def _generate(prompt):
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text.strip()

def pick_best_topic(topics):
    if not topics:
        return None
    if len(topics) == 1:
        return topics[0]

    headlines = "\n".join(f"{i+1}. [{t['source']}] {t['title']}" for i, t in enumerate(topics))
    prompt = PICK_PROMPT.format(count=len(topics), headlines=headlines)

    try:
        result = _generate(prompt)
        match = re.search(r'\d', result)
        pick = int(match.group()) - 1 if match else 0
        return topics[pick] if 0 <= pick < len(topics) else topics[0]
    except Exception:
        return topics[0]

def generate_post(topic):
    prompt = POST_PROMPT.format(
        title=topic["title"],
        summary=topic["summary"],
        source=topic["source"]
    )
    return {
        "topic": topic["title"],
        "source": topic["source"],
        "post": _generate(prompt)
    }
