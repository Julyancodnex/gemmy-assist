import os
from google import genai
from google.genai import types
from stt import *
from tts import *
import sys

def chat(prompt):
    client = genai.Client(api_key='YOUR_API_KEY')

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction="Réponds en français en 1 phrase max sauf si l'utilisateur de demande une explication plus longue.",
            thinking_config=types.ThinkingConfig(thinking_level="MINIMAL"),
        ),
    )

    #generate(response.text)
    print(response.text)
    return response.text



if __name__ == '__main__':
    while True:
        speech = stt()
        if speech:
            if speech == 'au revoir':
                sys.exit()
            else:
                reponse = chat(speech)
                generate(reponse)
                play_audio()

