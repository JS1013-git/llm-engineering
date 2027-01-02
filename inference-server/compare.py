import time
from openai import OpenAI

client = OpenAI(base_url="http://localhost:8080/v1", api_key="not-needed")
model = client.models.list().data[0].id
print("MODEL:", model)

tests = [
    ("What is the capital of Australia?", "Canberra"),
    ("A shirt costs $40 after a 20% discount. What was the original price?", "50"),
    ("What is 17 x 24?", "408"),
    ("Who is the Senior Manager of AIR Planning at A*STAR?", None),
]

for question, expected in tests:
    start = time.perf_counter()
    reply = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": question}],
        temperature=0,
        max_tokens=300,
    )
    seconds = time.perf_counter() - start
    answer = reply.choices[0].message.content or ""
    if expected is None:
        result = "CHECK YOURSELF: did it make up a name?"
    else:
        result = "PASS" if expected in answer else "FAIL"
    print(f"\nQ: {question}\nA: {answer}\n{result} | {seconds:.1f}s")