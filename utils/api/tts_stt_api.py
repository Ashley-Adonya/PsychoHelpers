from os import getenv
from dotenv import load_dotenv

from elevenlabs.client import ElevenLabs

def text_to_speech(text):
    load_dotenv()

    client = ElevenLabs(
        api_key = getenv("ELEVENLABS_API_KEY")
    )



    return client.text_to_speech.convert(
        text = text,
        voice_id=getenv("ELEVENLABS_VOICE_ID"),
        model_id=getenv("ELEVENLABS_MODEL_TTS_ID"),
        output_format=getenv("ELEVENLABS_OUTPUT_FORMAT"),
    )


def speech_to_text(audio):
    load_dotenv()


    client = ElevenLabs(
        api_key = getenv("ELEVENLABS_API_KEY")
    )

    return client.speech_to_text.convert(
       file=audio,
        model_id = getenv("ELEVENLABS_MODEL_STT_ID"),
        tag_audio_events=True,
    )



