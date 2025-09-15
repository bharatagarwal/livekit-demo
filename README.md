# i3w - Hindi Voice Assistant

A conversational AI voice assistant built with LiveKit that communicates in Hindi/Hinglish, designed as a companion for students.

## Features

- **Voice-to-Voice Communication**: Real-time speech recognition and text-to-speech
- **Hindi/Hinglish Support**: Responds in conversational Hinglish suitable for teenagers
- **Multiple TTS Options**: Supports both Cartesia and ElevenLabs text-to-speech
- **Real-time Processing**: Built on LiveKit for low-latency voice interactions

## Prerequisites

- Python 3.8+
- LiveKit account and API credentials
- OpenAI API key
- Cartesia API key (or ElevenLabs API key)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd i3w
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file with your API keys:
```env
LIVEKIT_URL=your_livekit_url
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
OPENAI_API_KEY=your_openai_api_key
CARTESIA_API_KEY=your_cartesia_api_key
```

## Usage

Run the voice assistant:
```bash
python main.py
```

The assistant will:
- Listen for Hindi speech input
- Process the conversation through OpenAI's LLM
- Respond with natural Hinglish speech using Cartesia TTS
- Maintain an engaging, companion-like personality

## Configuration

### TTS Provider
The project is currently configured to use Cartesia TTS with a Hindi voice. To switch to ElevenLabs, uncomment the ElevenLabs configuration in `main.py` and comment out the Cartesia configuration.

### Voice Settings
- **Cartesia**: Uses "sonic-2" model with a specific Hindi voice ID
- **ElevenLabs**: Configured for multilingual voice with custom voice settings

## Project Structure

```
i3w/
├── main.py              # Main application entry point
├── requirements.txt     # Python dependencies
├── .env                # API keys (create this file)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Dependencies

- **livekit-agents**: Real-time voice agent framework
- **openai**: LLM and STT services
- **cartesia**: Text-to-speech service
- **silero**: Voice activity detection
- **python-dotenv**: Environment variable management

## License

[Add your license here]