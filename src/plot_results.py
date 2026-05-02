import matplotlib.pyplot as plt

# Your results
metrics = ["Accuracy", "Abstention", "Hallucination"]

strict = [0.74, 0.06, 0.20]
friendly = [0.81, 0.00, 0.19]

x = range(len(metrics))

plt.figure()

plt.bar([i - 0.2 for i in x], strict, width=0.4, label="Strict")
plt.bar([i + 0.2 for i in x], friendly, width=0.4, label="Friendly")

plt.xticks(x, metrics)
plt.xlabel("Metrics")
plt.ylabel("Score")
plt.title("LLM Evaluation: Strict vs Friendly Prompting")
plt.legend()

plt.tight_layout()
plt.savefig("results/comparison_chart.png")

plt.show()