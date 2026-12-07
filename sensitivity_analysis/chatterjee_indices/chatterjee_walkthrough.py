"""
This python script taken from Medium article "Beyond Pearson and
Spearman (or Kenal): Understanding Chatterjee's Correlation
Coefficient" written by Anirban Mukherjee on November 22, 2024 and
accessed on December 7, 2026.
"""
import numpy as np
from scipy.stats import pearsonr, spearmanr, kendalltau, rankdata
import matplotlib.pyplot as plt

# Generate different sets of data
# Fully deterministic linear
X_Detlinear = np.linspace(0, 10, 100)
Y_Detlinear = 3 * X_Detlinear

# Linear relationship
X_linear = np.linspace(0, 10, 100)
Y_linear = 3 * X_linear + np.random.normal(0, 2, size=100)

# Monotonic (non-linear) relationship
X_monotonic = np.linspace(0, 10, 100)
Y_monotonic = np.sqrt(X_monotonic) + np.random.normal(0, 0.2, size=100)

# Non-monotonic (sinusoidal) relationship
X_sinusoidal = np.linspace(0, 2 * np.pi, 100)
Y_sinusoidal = np.sin(X_sinusoidal) + np.random.normal(0, 0.1, size=100)

# Independent relationship
X_independent = np.random.uniform(0, 10, 100)
Y_independent = np.random.uniform(0, 10, 100)

## Now let's visualize these relationships

datasets = {
    "Deterministic Linear":       (X_Detlinear,   Y_Detlinear),
    "Linear Relationship":        (X_linear,      Y_linear),
    "Monotonic Relationship":     (X_monotonic,   Y_monotonic),
    "Non-Monotonic Relationship": (X_sinusoidal,  Y_sinusoidal),
    "Independent Relationship":   (X_independent, Y_independent),
}

plt.figure(figsize=(12,8))
for i, (title, (X, Y)) in enumerate(datasets.items(), 1):
    plt.subplot(2, 3, i)
    plt.scatter(X, Y, alpha=0.7)
    plt.title(title)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)

plt.tight_layout()
plt.savefig("chatterjee_walkthrough.png", bbox_inches="tight")
plt.close()

def chatt_corr(X, Y):
    n = len(X)
    sorted_indices = np.argsort(X)
    Y_sorted = Y[sorted_indices]
    ranks = rankdata(Y_sorted, method="average")
    l_values = n - np.searchsorted(np.sort(Y), Y_sorted, side="left")
    denominator = 2 * np.sum(l_values * (n - l_values))
    if denominator == 0:
        raise ValueError("Chatterjee correlation is undefined when Y is constant.")

    rank_diffs = np.abs(np.diff(ranks))
    return 1 - (n * np.sum(rank_diffs)) / denominator

def compare_correlations(X, Y):
    pearson, _ = pearsonr(X, Y)
    spearman, _ = spearmanr(X, Y)
    kendall, _ = kendalltau(X, Y)
    chatterjee = chatt_corr(X, Y)
    return {
        "Pearson": pearson,
        "Spearman": spearman,
        "Kendall": kendall,
        "Chatterjee": chatterjee
    }

results = {name: compare_correlations(X, Y) for name, (X, Y) in datasets.items()}

def print_results_table(results):
    relationships = tuple(results)
    methods = tuple(next(iter(results.values())))
    columns = ("Method",) + relationships
    rows = [
        [method] + [f"{results[relationship][method]:.3f}" for relationship in relationships]
        for method in methods
    ]
    widths = [
        max(len(column), *(len(row[index]) for row in rows))
        for index, column in enumerate(columns)
    ]
    print(" | ".join(column.ljust(widths[index]) for index, column in enumerate(columns)))
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(" | ".join(value.ljust(widths[index]) for index, value in enumerate(row)))

print_results_table(results)
