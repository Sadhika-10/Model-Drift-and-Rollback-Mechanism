import json
from time import perf_counter

from starter import solve


with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Create a copy of the original data.
experiment_data = data.copy()

# Shift the incoming income feature by replacing normal values with unusually small values.
experiment_data["windows"] = [
    [1, 2, 3, 4],
    [1, 2, 3, 4],
    [1, 2, 3, 4],
    [1, 2, 3, 4],
]

# Measure execution time.
start = perf_counter()
result = solve(experiment_data)
end = perf_counter()

print("Experiment Results")
print("------------------")
print("History:", result["history"])
print("Rollback at window:", result["rolled_back_at"])
print("Verified:", result["verified"])
print("Processing time:", round(end - start, 6), "seconds")

# Monitoring windows represent one hour each.
if result["rolled_back_at"] is not None:
    print(
        "Rollback occurred after",
        result["rolled_back_at"] + 1,
        "monitoring windows.",
    )