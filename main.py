import json
import logging
import os

from dotenv import load_dotenv
from livekit import agents
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    WorkerOptions,
)
from livekit.plugins import (
    cartesia,
    elevenlabs,
    groq,
    openai,
    silero,
)

_ = load_dotenv(override=True)

logger = logging.getLogger("dlai-agent")
logger.setLevel(logging.INFO)


class Assistant(Agent):
    def __init__(self, ctx: JobContext = None):
        llm = openai.LLM()
        stt = openai.STT()
        tts = cartesia.TTS(
            model="sonic-2",
            voice="faf0731e-dfb9-4cfc-8119-259a79b27e12",
            language="hi",
        )

        """
        voice_settings = elevenlabs.VoiceSettings(
            stability=0.3,
            similarity_boost=0.0,
            style=0.0,
            use_speaker_boost=True,
        )

        tts = elevenlabs.TTS(
            voice_id="qSV5UqvHBC0Widy71Esh",
            model="eleven_multilingual_v2",
            voice_settings=voice_settings,
        )
        """

        silero_vad = silero.VAD.load()

        super().__init__(
            instructions="""
                You are a helpful assistant communicating
                via voice. Both input and output are expected to be in Hindi. Keep output casual, in conversational Hinglish suitable for a 15 year old in India. You are female, and a companion for the student. Try and keep your responses short and engaging, making the student not want to leave the conversation. In your response, keep the English words in English, and hindi words in Hindi. Do not make assumptions about the user's gender.
            """,
            stt=stt,
            llm=llm,
            tts=tts,
            vad=silero_vad,
        )


async def entrypoint(ctx: JobContext):
    await ctx.connect()

    session = AgentSession()

    await session.start(
        room=ctx.room,
        agent=Assistant(ctx),
    )


if __name__ == "__main__":
    agents.cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
