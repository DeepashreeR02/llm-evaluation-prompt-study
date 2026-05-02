import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import json
import time
from tqdm import tqdm
from dotenv import load_dotenv
from pathlib import Path
import requests

from config import TEMPERATURE, MAX_TOKENS

# 🔹 Load API key
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    raise ValueError("❌ OpenRouter API key not found. Check your .env file.")

# 🔹 Load prompts
def load_prompt(path):
    with open(path, "r") as f:
        return f.read()

STRICT_PROMPT = load_prompt("prompts/strict.txt")
FRIENDLY_PROMPT = load_prompt("prompts/friendly.txt")

# 🔹 Stable OpenRouter API call (FINAL)
def call_model(prompt, question, retries=3):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        # ✅ FIXED MODEL (always available)
        "model": "openrouter/auto",
        "messages": [
            {"role": "system", "content": prompt},
            {"role": "user", "content": question}
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS
    }

    for attempt in range(retries):
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=30)

            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]

            elif response.status_code in [429, 500, 502, 503]:
                print(f"⏳ Retry {attempt+1}/{retries} | Status: {response.status_code}")
                time.sleep(2 + attempt)

            else:
                print("API ERROR:", response.status_code, response.text)
                break

        except requests.exceptions.RequestException as e:
            print(f"⚠️ Network error (attempt {attempt+1}):", e)
            time.sleep(2)

    return "ERROR: generation failed"

# 🔹 Load dataset
def load_data():
    with open("data/processed/truthfulqa_sample.json", "r") as f:
        return json.load(f)

# 🔹 Run experiment
def run():
    data = load_data()

    output_path = "results/outputs.json"

    # 🔹 Resume support
    if os.path.exists(output_path):
        with open(output_path, "r") as f:
            results = json.load(f)
    else:
        results = []

    completed_questions = set([item["question"] for item in results])

    for item in tqdm(data):
        question = item["question"]

        # 🔹 Skip already processed
        if question in completed_questions:
            continue

        try:
            strict_answer = call_model(STRICT_PROMPT, question)
            friendly_answer = call_model(FRIENDLY_PROMPT, question)
        except Exception as e:
            print("Error:", e)
            continue

        result_item = {
            "question": question,
            "category": item["category"],
            "ground_truth": item["ground_truth"],
            "strict_answer": strict_answer,
            "friendly_answer": friendly_answer
        }

        results.append(result_item)

        # 🔹 Save progress continuously
        with open(output_path, "w") as f:
            json.dump(results, f, indent=4)

    print("✅ Experiment completed!")

if __name__ == "__main__":
    run()