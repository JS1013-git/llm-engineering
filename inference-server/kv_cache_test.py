import time
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8080/v1", api_key="not-needed")

def ask(label, prompt, temperature=0.2):
    start = time.perf_counter()
    first = None
    chunks = 0
    print(f"\n--- {label} ---")
    stream = client.chat.completions.create(
        model="smollm2",
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        max_tokens=80,
        stream=True,
    )
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            if first is None:
                first = time.perf_counter()
            chunks += 1
            print(chunk.choices[0].delta.content, end="", flush=True)
    if first is None:
        print("No text returned")
        return
    end = time.perf_counter()
    print(f"\nFirst token: {first - start:.2f}s")
    print(f"Speed: about {chunks / (end - first):.1f} tokens/s")

ask("1. Short prompt", "What is a tokenizer? Answer in one sentence.")

long_text = "The shop opens at 9am and closes at 6pm. " * 80
ask("2. Long prompt", long_text + "When does it open?")
ask("3. Same long text, new question", long_text + "When does it close?")