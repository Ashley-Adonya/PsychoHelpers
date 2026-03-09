import requests
import os
from dotenv import load_dotenv


def generate_response_gemini(contents, sys_prompt):
    load_dotenv()

    result = requests.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent", headers={
        "x-goog-api-key":os.getenv("GEMINI_API_KEY") ,
        'Content-Type': 'application/json'
    }, 
    json = {
        "system_instruction": {
        "parts": [
            {
            "text": sys_prompt,
            }
        ]
        },
        "contents": contents
    }
    )
    if result.status_code == 200:
        return result.json()["candidates"][0]['content']['parts'][0]['text']
    else:
        raise Exception(f"gemini api not working result: {result.json()}")


def generate_response_openai(contents, model="gpt-5", url="https://api.openai.com/v1/responses"):
    load_dotenv()

    result = requests.post(url, headers={
      "Authorization" : f"Bearer {os.getenv("OPENAI_API_KEY")}" ,
        'Content-Type': 'application/json',

    }, 
    json = {
       "model": model,
        "messages": contents
    }
    )
    if result.status_code == 200:
        return result.json()["choices"][0]["message"]["content"] 
        
    raise Exception(f"open ai api not working result: {result.text}")
