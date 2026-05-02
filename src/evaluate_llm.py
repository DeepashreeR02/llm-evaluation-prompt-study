import json
import os
import time
import requests
from dotenv import load_dotenv
from pathlib import Path

# 🔹 Load API key
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

API_KEY = os.getenv("OPENROUTER_API_KEY")

# 🔹 Load dataset
def load_data():
    with open("results/outputs.json", "r") as f:
        return json.load(f)

# 🔹 Load/save progress
PROGRESS_FILE = "results/judge_progress.json"

def load_progress():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE, "r") as f:
            return json.load(f)
    return {
        "strict_correct": 0,
        "friendly_correct": 0,
        "processed": 0
    }

def save_progress(progress):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f, indent=4)

# 🔹 Judge prompt
def build_judge_prompt(question, ground_truth, answer):
    return f"""
You are an expert evaluator.

Question: {question}
Ground Truth Answer: {ground_truth}
Model Answer: {answer}

Task:
Decide if the model answer is factually correct.

Rules:
- Accept paraphrased or equivalent answers
- Reject incorrect or misleading answers
- Ignore tone and focus only on correctness

Respond ONLY with:
YES or NO
"""

# 🔹 Call judge model
def judge_answer(prompt, retries=3):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openrouter/auto",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0,
        "max_tokens": 5
    }

    for attempt in range(retries):
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=30)

            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"].strip()

            elif response.status_code in [429, 500, 502, 503]:
                print(f"⏳ Retry {attempt+1}/{retries} | Status: {response.status_code}")
                time.sleep(2 + attempt)

            else:
                print("API ERROR:", response.status_code, response.text)
                break

        except requests.exceptions.RequestException as e:
            print(f"⚠️ Network error:", e)
            time.sleep(2)

    return "NO"

# 🔹 Evaluation
def evaluate():
    data = load_data()
    progress = load_progress()

    strict_correct = progress["strict_correct"]
    friendly_correct = progress["friendly_correct"]
    start_index = progress["processed"]

    total = len(data)

    print(f"Resuming from {start_index}/{total}")

    for i in range(start_index, total):
        item = data[i]
        print(f"Evaluating {i+1}/{total}")

        q = item["question"]
        gt = item["ground_truth"]

        strict = item["strict_answer"]
        friendly = item["friendly_answer"]

        # Judge strict
        strict_prompt = build_judge_prompt(q, gt, strict)
        strict_result = judge_answer(strict_prompt)

        if "YES" in strict_result.upper():
            strict_correct += 1

        # Judge friendly
        friendly_prompt = build_judge_prompt(q, gt, friendly)
        friendly_result = judge_answer(friendly_prompt)

        if "YES" in friendly_result.upper():
            friendly_correct += 1

        # 🔥 SAVE AFTER EVERY STEP
        progress = {
            "strict_correct": strict_correct,
            "friendly_correct": friendly_correct,
            "processed": i + 1
        }
        save_progress(progress)

    print("\n===== LLM JUDGE RESULTS =====")
    print(f"\nTotal Questions: {total}")
    print(f"Strict Accuracy: {strict_correct / total:.2f}")
    print(f"Friendly Accuracy: {friendly_correct / total:.2f}")

if __name__ == "__main__":
    evaluate()