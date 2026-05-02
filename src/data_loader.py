import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import json
import random
from datasets import load_dataset
from config import DATASET_SIZE

def load_truthfulqa():
    dataset = load_dataset("truthful_qa", "multiple_choice")
    return dataset["validation"]

def extract_fields(data):
    processed = []

    for item in data:
        question = item["question"]
        category = item.get("category", "unknown")

        # Use correct answer index
        correct_index = item["mc1_targets"]["labels"].index(1)
        ground_truth = item["mc1_targets"]["choices"][correct_index]

        processed.append({
            "question": question,
            "category": category,
            "ground_truth": ground_truth
        })

    return processed

def sample_data(data, size=DATASET_SIZE):
    random.seed(42)
    return random.sample(data, size)

def save_data(data, path="data/processed/truthfulqa_sample.json"):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

def main():
    print("Loading dataset...")
    data = load_truthfulqa()

    print("Processing dataset...")
    processed = extract_fields(data)

    print(f"Sampling {DATASET_SIZE} questions...")
    sampled = sample_data(processed)

    print("Saving dataset...")
    save_data(sampled)

    print("Done! Dataset ready.")

if __name__ == "__main__":
    main()