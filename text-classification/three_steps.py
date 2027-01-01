import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

name = "distilbert-base-uncased-finetuned-sst-2-english"
tokenizer = AutoTokenizer.from_pretrained(name)
model = AutoModelForSequenceClassification.from_pretrained(name)

# 1. Tokenizer: text to numbers
inputs = tokenizer("I love learning about AI!", return_tensors="pt")
print(inputs["input_ids"])

# 2. Model: calculate scores
with torch.no_grad():
    outputs = model(**inputs)

# 3. Post-processing: scores to a readable answer
scores = torch.softmax(outputs.logits, dim=-1)[0]
best = int(scores.argmax())
print(model.config.id2label[best], round(float(scores[best]), 3))