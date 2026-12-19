import subprocess
from llama_cpp import Llama
from ears import listen

VOICE = "Ava (Premium)"
WAKE_WORDS = ["hey ava", "hey eva", "hi ava", "wake up ava", "wake up eva", "ava", "eva"]

APPS = {
    "whatsapp": "WhatsApp",
    "safari": "Safari",
    "chrome": "Google Chrome",
    "brave": "Brave Browser",
    "mail": "Mail",
    "notes": "Notes",
    "terminal": "Terminal",
    "calculator": "Calculator",
    "music": "Music",
}

llm = Llama(model_path="models/qwen2.5-3b-instruct-q4_k_m.gguf", n_ctx=2048, verbose=False)

messages = [
    {"role": "system", "content": "You are Ava, a witty, warm and slightly sarcastic offline assistant on Sunny's Mac. Keep answers short, one or two sentences."}
]

def speak(text):
    subprocess.run(["say", "-v", VOICE, text])

def has_wake_word(text):
    t = text.lower()
    return any(w in t for w in WAKE_WORDS)

def strip_wake_word(text):
    t = text.lower()
    for w in sorted(WAKE_WORDS, key=len, reverse=True):
        t = t.replace(w, "")
    return t.strip(" ,.!?")

def try_open_app(question):
    q = question.lower().strip()
    if not q.startswith("open "):
        return False
    app = q[5:].strip(" .!?")
    name = APPS.get(app, app.title())
    result = subprocess.run(["open", "-a", name], capture_output=True)
    if result.returncode == 0:
        speak("Opening " + name)
    else:
        speak("I couldn't find " + name)
    return True

asleep = False
speak("Ava is ready.")

while True:
    text = listen(4)
    if not text:
        continue
    print("Heard:", text)
    low = text.lower()

    if asleep:
        if has_wake_word(low) and "wake" in low:
            asleep = False
            speak("I'm back. Yes?")
        continue

    if not has_wake_word(low):
        continue

    if "sleep" in low:
        asleep = True
        speak("Going quiet. Say wake up Ava when you need me.")
        continue

    if "goodbye" in low or "quit" in low:
        speak("Goodbye Sunny.")
        break

    question = strip_wake_word(text)
    if len(question) < 3:
        speak("Yes?")
        question = listen(10)
        if not question:
            speak("I didn't catch that.")
            continue

    print("You:", question)

    if try_open_app(question):
        continue

    messages.append({"role": "user", "content": question})
    out = llm.create_chat_completion(messages=messages, max_tokens=200)
    reply = out["choices"][0]["message"]["content"].strip()
    print("Ava:", reply)
    messages.append({"role": "assistant", "content": reply})
    speak(reply)
