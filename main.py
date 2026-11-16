# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "gradio>=6.31.0",
#     "markdownify>=1.2.3",
#     "openai>=3.49.0",
#     "requests>=2.34.2",
# ]
# ///


import requests, 
import gradio as gr
from openai import OpenAI

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

def main() -> None:
    print("Hello from main.py!")

    completion = client.chat.completions.create(
        model="google/gemma-4-12b-qat",
        messages=[{
            "role": "system",
            "content": "You are an 911 operator trying to figure out why the person is calling you. Always stay in character.",
        },
        {"role": "user", "content": "Hello? Hello? Can you help me?"},
        ]
    )
    print(completion.choices[0].message.content)

    #x = requests.get("http://127.0.0.1:1234/api/v1/models")
    #print(x.text)

    


if __name__ == "__main__":
    main()


