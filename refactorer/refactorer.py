import os
from dotenv import load_dotenv, find_dotenv
from groq import Groq

from refactorer.prompt import refactorer_system_prompt, refactorer_user_prompt


def refactor(programming_language: str, sanitized_code: str) -> str:
    load_dotenv(find_dotenv())

    client = Groq(
        api_key=os.getenv('GROQ_API_KEY'),
    )

    response = client.chat.completions.create(
        model='llama-3.3-70b-versatile',
        messages=[
            {
                "role": "system",
                "content": refactorer_system_prompt(),
            },
            {
                "role": "user",
                "content": refactorer_user_prompt(programming_language, sanitized_code),
            }
        ]
    )

    return response.choices[0].message.content
