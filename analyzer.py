import anthropic
import os
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

# Load the API key from .env file
load_dotenv()


def analyze_post(post_text):
    # Create the Claude client
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    # Send the post to Claude
    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": f"Please review this LinkedIn post draft:\n\n{post_text}"}
        ]
    )

    # Extract and return the response text
    return message.content[0].text