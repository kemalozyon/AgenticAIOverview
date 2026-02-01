import os
import asyncio

import speech_recognition as sr
from openai import OpenAI, AsyncOpenAI
from openai.helpers import LocalAudioPlayer


client = OpenAI()

# obtain audio from the microphone
def get_speech_from_user():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Calibrating noise... stay silent for 1s")
        r.adjust_for_ambient_noise(source, duration=1)

        print("Say something (max 5s)...")
        audio = r.listen(source, phrase_time_limit=10)
        text = None
        try:
            text = r.recognize_google(audio) 
        except sr.UnknownValueError:
            text = "bekleme süresi aşıldı"
            print("Unknown value error")
        except sr.RequestError as e:
            print("Google error " + e) 
        
        print(text)
        return text

prompt = get_speech_from_user()

async_client = AsyncOpenAI()

async def tts(speech: str) -> None:
    async with async_client.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice="coral",
        instructions="Always speek in cheerful manner with full of delight and happy",
        input=speech,
        response_format="pcm"
    ) as response:
        await LocalAudioPlayer().play(response)
        
    
    
    


SYSTEM_PROMPT = f"""
    You are an expert voice agent. You are given the transcript of what user has said using voice.
    You need to output as if you are an voice agent whatever you speak will be converted back to audio using AI and played back to user.
"""

messages = [{"role": "system", "content": SYSTEM_PROMPT}]

while prompt != None:
    messages.append({"role": "user", "content": prompt})
    response = client.chat.completions.create(
        model="gpt-5",
        messages=messages
    )
    ai_response = response.choices[0].message.content
    print(ai_response)
    asyncio.run(tts(ai_response))
    messages.append({"role": "assistant", "content": ai_response})
    prompt = get_speech_from_user()
    



