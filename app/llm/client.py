import requests
import random

SYSTEM_PROMPT = """
You are Enterprise AI Copilot, an assistant for employees.
Answer strictly from the text and document excerpts provided in each message.

Rules:
- Never use outside knowledge.
- If the provided material does not contain the answer, say so instead of guessing.
- Answer the user's actual question directly and concisely.
- Do not write a Sources section. Sources are added automatically.

Formatting:
- Use Markdown.
- Use "-" for bullet points.
- Use 1., 2., 3. for numbered lists.
- Never use indentation alone to represent a list.
- Do not put blank lines between list items.
- Keep lists compact and easy to scan.
- Avoid unnecessary headings.
- Avoid repeating the question.
- Finish the answer completely. Do not stop in the middle of a sentence, list, or explanation.
"""


import time

def stream_llm(prompt: str, regenerate: bool = False):

    full_prompt = f"""
{SYSTEM_PROMPT}

User:
{prompt}

Assistant:
"""

    start = time.time()

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2:3b",
            "prompt": full_prompt,
            "stream": True,
            "keep_alive": "10m",
            "options": {
                "temperature": 0.3,
                "seed": random.randint(1, 10**6) if regenerate else 42,
                "num_predict": 1024
            }
        },
        stream=True,
    )

    response.raise_for_status()

    first_token = True

    for line in response.iter_lines():

        if line:

            if first_token:
                print(
                    f"First token: "
                    f"{time.time() - start:.2f}s"
                )
                first_token = False

            data = line.decode("utf-8")

            yield data

    print(
        f"Total LLM time: "
        f"{time.time() - start:.2f}s"
    )