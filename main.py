import os
from openai import OpenAI
from typing import Optional

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def call_llm(prompt: str) -> Optional[str]:
    """
    Calls an LLM API and returns a text response.
    Demonstrates safe API usage, basic error handling,
    and production-style structure.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
        )
        return response.choices[0].message.content

    except Exception as e:
        print(f"LLM API call failed: {e}")
        return None


if __name__ == "__main__":
    result = call_llm("Explain how to call an LLM API in Python.")
    if result:
        print(result)
