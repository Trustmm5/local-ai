🎙️ LocalAI Check
A fully offline, voice-controlled AI agent for Mac.
🔒 No cloud. No API keys. Your voice never leaves your computer.

✨ What is this?
LocalAI Check is a personal AI assistant that runs entirely on your own machine. You talk to it, it understands you with a local speech model, thinks with a local language model, and answers back in a spoken voice.

🚀 Features
• 🎤 Voice input using Whisper (faster-whisper), fully offline
• 🧠 Local brain using a Qwen 2.5 3B model through llama.cpp
• 🔊 Spoken replies using the built-in macOS voice
• 🪄 Wake word so it only responds when you call it
• 📂 Opens apps by voice, like WhatsApp, Safari and Notes
• 🔒 Private by design, with no internet needed after setup

🗂️ Project files
File	What it does
brain.py	Text-only chat with the local language model
ears.py	Records a few seconds of audio and turns it into text
listen.py	Continuous listening that stops when you stop talking
voice_agent.py	The main voice agent: wake word, app opening, spoken replies
🛠️ Setup
# 1. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install the requirements
pip install llama-cpp-python faster-whisper sounddevice "numpy<2" torch silero-vad

# 3. Download a GGUF model into a folder called models
#    Example: qwen2.5-3b-instruct-q4_k_m.gguf

# 4. Run the voice agent
python3 voice_agent.py
🗺️ Roadmap
[x] Local text brain
[x] Voice input and spoken replies
[x] Open apps by voice
[ ] Connect continuous listening (listen.py) to the main agent
[ ] Send WhatsApp messages and files by voice
[ ] Send email by voice
[ ] Menu bar icon to start and stop listening
📄 License
Released under the MIT License. Free to use, change and share.
👤 Author
Built by Ankush
🔗 LinkedIn | 🐙 GitHub
