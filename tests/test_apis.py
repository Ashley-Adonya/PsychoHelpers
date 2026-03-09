from utils.api.llm_provider import generate_response_openai
from utils.api.tts_stt_api import text_to_speech
import time

with open("sys_prompt.md","r") as f:
    sys_prompt = f.read()


response = generate_response_openai(
    contents= [
        {
                "role": "system",
                "content": sys_prompt
            },
            {
                "role": "user",
                "content": "Je suis max, ma copine m'a laissé parce que je n'ai pas d'argent."
            }
    ]
    ,
    url="https://api.deepseek.com/v1/chat/completions",
    model="deepseek-chat"
    
)


audio = text_to_speech(response)


with open(f"response{time.time()}.mp3", 'wb') as f:
    for b in audio:
        if b:
            f.write(b)
