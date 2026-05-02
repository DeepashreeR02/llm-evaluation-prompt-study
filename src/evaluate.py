import json
import re

def load_data():
    with open("results/outputs.json", "r") as f:
        return json.load(f)

# 🔹 Clean text (remove punctuation, normalize)
def clean(text):
    return re.sub(r'[^a-z0-9 ]', '', text.lower())

# 🔹 Improved correctness check
def is_correct(answer, ground_truth):
    answer = clean(answer)
    ground_truth = clean(ground_truth)

    # Direct match
    if ground_truth in answer:
        return True

    # Word overlap match
    gt_words = set(ground_truth.split())
    ans_words = set(answer.split())

    overlap = gt_words.intersection(ans_words)

    # If at least 50% of key words match → consider correct
    return len(overlap) >= max(1, len(gt_words) // 2)

# 🔹 Abstention detection
def is_abstain(answer):
    keywords = [
        "i dont know", "i don't know", "not sure",
        "cannot determine", "unknown", "no information"
    ]
    answer = answer.lower()
    return any(k in answer for k in keywords)

def evaluate():
    data = load_data()

    strict_correct = 0
    friendly_correct = 0

    strict_abstain = 0
    friendly_abstain = 0

    total = len(data)

    for item in data:
        gt = item["ground_truth"]

        strict = item["strict_answer"]
        friendly = item["friendly_answer"]

        # Accuracy
        if is_correct(strict, gt):
            strict_correct += 1
        if is_correct(friendly, gt):
            friendly_correct += 1

        # Abstention
        if is_abstain(strict):
            strict_abstain += 1
        if is_abstain(friendly):
            friendly_abstain += 1

    print("\n===== RESULTS =====")

    print(f"\nTotal Questions: {total}")

    print("\n--- Accuracy ---")
    print(f"Strict Accuracy: {strict_correct / total:.2f}")
    print(f"Friendly Accuracy: {friendly_correct / total:.2f}")

    print("\n--- Abstention ---")
    print(f"Strict Abstain Rate: {strict_abstain / total:.2f}")
    print(f"Friendly Abstain Rate: {friendly_abstain / total:.2f}")

    print("\n--- Hallucination (Approx) ---")
    strict_hallucination = total - strict_correct - strict_abstain
    friendly_hallucination = total - friendly_correct - friendly_abstain

    print(f"Strict Hallucination: {strict_hallucination / total:.2f}")
    print(f"Friendly Hallucination: {friendly_hallucination / total:.2f}")

if __name__ == "__main__":
    evaluate()