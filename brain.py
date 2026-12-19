from llama_cpp import Llama

MODEL_PATH = "models/qwen2.5-3b-instruct-q4_k_m.gguf"

print("Loading Agent's brain, please wait...")
llm = Llama(model_path=MODEL_PATH, n_ctx=2048, verbose=False)

SYSTEM_PROMPT = "You are Agent, a helpful offline assistant running on Sunny's Mac. Keep answers short."

print("Agent is ready. Type 'quit' to stop.")

while True:
    user_text = input("You: ")
    if user_text.strip().lower() == "quit":
        break
    reply = llm.create_chat_completion(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text},
        ],
        max_tokens=200,
    )
    print("Agent:", reply["choices"][0]["message"]["content"])
