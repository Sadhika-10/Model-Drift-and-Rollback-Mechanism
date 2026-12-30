
import json
from math import log


def shares(values, edges):
    """Calculate the share of values in each group."""
    n = [0] * (len(edges) + 1)

    for v in values:
        n[sum(v >= e for e in edges)] += 1

    return [x / len(values) for x in n]


def solve(d):

    # Start with the latest model (v2)
    live = len(d["versions"]) - 1

    history = []
    strikes = 0
    rolled_back_at = None

    # Check every incoming data window
    for hour, values in enumerate(d["windows"]):

        # Handle empty data windows
        if not values:
            history.append({
                "drift": None,
                "version": d["versions"][live]["name"]
            })
            continue

        # TODO 1: Calculate PSI
        actual = shares(values, d["edges"])

        drift = 0.0

        for expected, observed in zip(d["train"], actual):

            # Avoid zero shares in PSI calculation
            expected = max(expected, 0.001)
            observed = max(observed, 0.001)

            drift += (
                (observed - expected)
                * log(observed / expected)
            )

        # TODO 2: Count consecutive dangerous windows
        if drift > d["limit"]:
            strikes += 1
        else:
            strikes = 0

        # Automatic rollback: v2 to v1 only once
        if (
            strikes >= d["patience"]
            and live > 0
            and rolled_back_at is None
        ):
            live -= 1
            rolled_back_at = hour

        # Save the current drift and active model
        history.append({
            "drift": round(drift, 2),
            "version": d["versions"][live]["name"]
        })

    # TODO 3: Verify the running model
    active_model = d["versions"][live]

    verified = all(
        (item["x"] >= active_model["threshold"]) == item["yes"]
        for item in d["check"]
    )

    return {
        "history": history,
        "rolled_back_at": rolled_back_at,
        "verified": verified
    }


if __name__ == "__main__":

    with open("data.json", "r") as f:
        data = json.load(f)

    with open("expected.json", "r") as f:
        want = json.load(f)

    mine = solve(data)

    print(json.dumps(mine, indent=1, ensure_ascii=False))

    print("Same as expected.json:", mine == want)
