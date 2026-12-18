from openai import OpenAI
from scraper import fetch_website_contents

OLLAMA_BASE_URL = "http://localhost:11434/v1"
client = OpenAI(base_url=OLLAMA_BASE_URL, api_key="anything")

system_prompt = """
You summarize website text. Use ONLY facts stated in the text. Do not add outside knowledge. Do not comment on yourself, your knowledge, or whether the content is real.

Reply in exactly this format, using these headings and nothing else:

## Overview
Write one or two sentences saying what the page is about.

## Key details
- Each specific fact from the text (names, dates, numbers), one per line, starting with "- ".

## Key takeaways
- The three main points, one per line, starting with "- ".

Rules:
- Start each bullet with "- " on its own line.
- Only list a date if the text says what it refers to. Do not attach dates to other events.
- Do not invent names. If a name is not in the text, leave it out.
- Do not repeat these instructions, and do not repeat the same list twice.
- If the text has almost no information about its subject, reply with only:
## Overview
The page has little information to summarize.
"""

user_prompt_prefix = """
Summarize the following website text using only the facts it contains.
"""

def messages_for(website_text):
    return [
        {"role" : "system", "content" : system_prompt},
        {"role" : "user", "content" : user_prompt_prefix + website_text},
    ]

def summarize(url):
    website = fetch_website_contents(url)
    if len(website) < 200:
        return "The page has little information to summarize."
    response = client.chat.completions.create(
        model = "phi3",
        messages = messages_for(website),
        max_tokens = 600,
    )
    return response.choices[0].message.content
