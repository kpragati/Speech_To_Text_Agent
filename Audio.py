import base64
import os
import requests
from agno.agent import Agent, RunResponse   
from agno.media import Audio
from agno.models.openai import OpenAIChat

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

url = "https://openaiassets.blob.core.windows.net/$web/API/docs/audio/alloy.wav"
response = requests.get(url)
response.raise_for_status()
wav_data = response.content

agent = Agent(
    model=OpenAIChat(id="gpt-4o-audio-preview", modalities=["text"]),
    markdown=True,
)
agent.print_response(
    "What is in this audio?", audio=[Audio(content=wav_data, format="wav")]
)