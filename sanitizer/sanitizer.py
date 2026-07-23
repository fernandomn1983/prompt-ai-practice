import os

from groq import Groq
from dotenv import load_dotenv, find_dotenv
import json

from sanitizer.prompt import sanitizer_prompt


def sanitize(raw_code):
    load_dotenv(find_dotenv())

    client = Groq(
        api_key=os.getenv('GROQ_API_KEY'),
    )

    response = client.chat.completions.create(
        model='llama-3.3-70b-versatile',
        messages=[
            {
                "role": "user",
                "content": sanitizer_prompt(raw_code),
            }
        ]
    )

    audit_result = json.loads(response.choices[0].message.content)
    if not audit_result["isSafe"]:
        print(
            f"Revision of source code to be refactored. Some issues have found and sanitized: {audit_result['risks']}")
        return audit_result['sanitizedSourceCode']

    return raw_code
