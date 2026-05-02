# 📊 LLM Evaluation: Friendliness vs Accuracy

> Does making AI more conversational improve accuracy — or just make it *look* more accurate?

This project explores how **prompt tone (Strict vs Friendly)** impacts the behavior and evaluation of Large Language Models (LLMs).

---

## 🔍 Problem Statement

Modern AI systems are designed to be helpful and conversational.  
But this raises an important question:

> Does friendliness improve correctness — or just change how we measure it?

---

## 🧠 Key Insight

> Prompt tone affects not just model outputs — but also how performance is evaluated.

---

## 🧪 Experiment Overview

We compare two prompting styles:

### 🔹 Strict Prompt
- Factual and concise  
- Can say “I don’t know”  
- Encourages cautious responses  

### 🔹 Friendly Prompt
- Conversational and helpful  
- Encourages answering  
- Produces more detailed responses  

---

## 📊 Results

| Metric        | Strict | Friendly |
|--------------|--------|----------|
| Accuracy     | 0.74   | 0.81     |
| Abstention   | 0.06   | 0.00     |
| Hallucination| 0.20   | 0.19     |

---

## ⚠️ Interpretation

- Friendly prompting increases **measured accuracy**
- Strict prompting increases **cautious behavior (abstention)**
- Hallucination remains **nearly unchanged**

👉 The key takeaway:

> Friendly responses are more verbose, increasing keyword overlap — which can inflate accuracy under common evaluation methods.

---

## 🗂️ Project Structure

```bash
LLM_Article/
│
├── src/
│   ├── data_loader.py
│   ├── run_experiment.py
│   ├── evaluate.py
│   └── utils.py
│
├── prompts/
│   ├── strict.txt
│   └── friendly.txt
│
├── data/
│   └── processed/
│       └── truthfulqa_sample.json
│
├── results/
│   ├── outputs.json
│   └── metrics.csv
│
├── visuals/
│   └── comparison_chart.png
│
├── config.py
├── .env
└── requirements.txt
```
## 🚀 How to Run the Project

### 1. Clone Repository

```bash
git clone <your-repo-link>
cd LLM_Article

# Install Dependencies
pip install -r requirements.txt

#Add API Key
Create a .env file: 
OPENROUTER_API_KEY=your_api_key_here

#Run Experiment
python src/run_experiment.py

This will:
Run both prompt styles
Store outputs in: results/outputs.json

Evaluate Results : python src/evaluate.py
This computes:
    Accuracy
    Abstention
    Hallucination

Try It Yourself (Hands-On)

This project is designed for experimentation.

🔹 Modify Prompts

Edit:

prompts/strict.txt
prompts/friendly.txt

Try:

Making strict prompts more cautious
Making friendly prompts more persuasive
🔹 Change Dataset Size

Edit config.py:

DATASET_SIZE = 50
🔹 Experiment Ideas
Force the model to always answer
Reduce verbosity
Try domain-specific questions
🔌 Using Different APIs

You can easily switch APIs depending on your use case.

🔹 OpenRouter (Current)
url = "https://openrouter.ai/api/v1/chat/completions"

🔹 OpenAI API
from openai import OpenAI

client = OpenAI(api_key="YOUR_KEY")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": prompt},
        {"role": "user", "content": question}
    ]
)

🔹 HuggingFace API
url = "https://api-inference.huggingface.co/models/google/flan-t5-large"


🔹 Local Models (Advanced)
ollama run mistral


🧠 Why API Choice Matters

Different APIs can:

Change response style
Affect latency
Influence evaluation outcomes


⚠️ Limitations
Rule-based evaluation may overestimate correctness
API routing can introduce variability
No semantic (LLM-as-judge) evaluation