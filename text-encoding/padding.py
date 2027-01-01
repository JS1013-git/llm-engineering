import torch
from transformers import AutoTokenizer, AutoModel

name = "distilbert-base-uncased-finetuned-sst-2-english"
tokenizer = AutoTokenizer.from_pretrained(name)
model = AutoModel.from_pretrained(name)

sentences = ["I love AI!", "This sentence is quite a bit longer than the first one."]
inputs = tokenizer(sentences, padding=True, truncation=True, return_tensors="pt")

print(inputs["input_ids"])
print(inputs["attention_mask"])
print(tokenizer.decode(inputs["input_ids"][0]))

with torch.no_grad():
    output = model(**inputs)
print(output.last_hidden_state.shape)