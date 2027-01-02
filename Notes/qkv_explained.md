# How Q, K and V work

Try the word **"apple"** in two sentences:

1. My **phone** is an **apple**
2. My **fruit** is an **apple**

Same word, but you know straight away that one is a company and the other is food.
How did you know? You looked back at "phone" or "fruit". **That's what QKV does.**

## Step by step

*(The percentages are made up to show the idea.)*

| Step | Sentence 1 | Sentence 2 |
|---|---|---|
| **Embedding** | apple = company **or** fruit? | apple = company **or** fruit? |
| **Ask (Q)** | "Which apple am I?" | "Which apple am I?" |
| **Match (Q × K)** | **phone 70%**, the rest 30% | **fruit 70%**, the rest 30% |
| **Collect (× V)** | Takes "technology" from phone | Takes "food" from fruit |
| **Update** | apple = **the company** | apple = **the food** |

Look at the first and last rows. Both start the **same** and end **different**.
Embedding alone can't tell them apart, and QKV is what makes the difference.

## What comes next changes too

- "My phone is an apple **and the battery...**"
- "My fruit is an apple **and it tastes...**"

## The full story in 4 lines

1. **Embedding** gives the word its general meaning.
2. **Q and K** find which earlier words can help.
3. **V** brings back their information.
4. The word now has its **exact meaning in this sentence**.

## Remember it in 4 words

> **Ask → Match → Collect → Update**
