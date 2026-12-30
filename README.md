Create a file named `README.md` in your VS Code project folder and paste the following content. This README is written professionally for your GitHub repository.

# ML05 – Model Drift Monitoring and Automatic Rollback

## Project Overview

This project implements a Machine Learning Model Drift Monitoring and Automatic Rollback System using Python.

The system monitors incoming data and compares its distribution with the original training data using Population Stability Index (PSI). When significant data drift is detected in two consecutive monitoring windows, the system automatically rolls back the active model from v2 to the previous version v1.

It also verifies the active model using predefined test cases to ensure that the rollback process works correctly.

## Objectives

- Monitor changes in incoming data distribution.
- Calculate Population Stability Index (PSI).
- Detect significant data drift.
- Prevent unnecessary rollback caused by temporary changes.
- Automatically roll back to a previous model version.
- Verify model predictions after rollback.

## Technologies Used

- Python 3
- Visual Studio Code
- JSON
- Git and GitHub

### Python Modules

- `json` – Reading input and expected output files.
- `math` – Calculating logarithms for PSI.
- `time` – Measuring experiment execution time.

## Project Structure

```
Model-Drift-and-Rollback-Mechanism/
│
├── starter.py
├── experiment.py
├── data.json
├── expected.json
├── .gitignore
└── README.md
```

## How It Works

1. The system starts with the latest model version (v2).
2. Incoming data is received in monitoring windows.
3. The system compares incoming data distribution with the training distribution.
4. PSI is calculated to measure data drift.
5. If PSI exceeds the configured threshold of 0.25, the system records a drift strike.
6. If two consecutive windows show significant drift, automatic rollback is triggered.
7. The active model changes from v2 to v1.
8. Finally, the system verifies the active model using predefined test cases.

### PSI Formula

```
PSI = Σ (Observed Share - Expected Share)
      × ln(Observed Share / Expected Share)
```

A minimum share of 0.001 is used to avoid zero values during logarithmic calculations.

## Configuration

The project uses the following configuration:

| Parameter                 | Value               |
| ------------------------- | ------------------- |
| Initial model             | v2                  |
| Previous model            | v1                  |
| PSI threshold             | 0.25                |
| Consecutive drift windows | 2                   |
| Rollback strategy         | One-time rollback   |
| Empty data window         | Reported as no data |

## How to Run the Project

### Prerequisites

Install Python 3 and Visual Studio Code.

### Step 1: Clone the repository

```
git clone https://github.com/Sadhika-10/Model-Drift-and-Rollback-Mechanism.git
```

### Step 2: Open the project folder

```
cd Model-Drift-and-Rollback-Mechanism
```

### Step 3: Run the main program

```
python starter.py
```

### Step 4: Run the experiment

```
python experiment.py
```

## Test Results

### Main Program

- PSI calculation completed successfully.
- Empty monitoring windows handled correctly.
- Consecutive drift detection worked correctly.
- Automatic rollback from v2 to v1 completed.
- Model verification returned `True`.
- Output matched `expected.json`.

**Expected confirmation:**

```
Same as expected.json: True
```

### Experiment Results

The experiment uses unusual income values to simulate a significant change in incoming data distribution.

| Metric                | Result           |
| --------------------- | ---------------- |
| PSI value             | 3.45             |
| Rollback triggered    | Yes              |
| Rollback window index | 1                |
| Active model          | v1               |
| Verification          | True             |
| Processing time       | 0.000131 seconds |

The experiment successfully demonstrated automatic rollback after two consecutive high-drift windows.

## Limitations

- Uses sample data rather than a real-time production dataset.
- Supports only two model versions.
- Rollback is demonstrated through simulation.
- PSI detects data distribution changes but does not directly measure model accuracy.
- Incorrect input formats or unit mismatches require separate correction.
- Model verification uses predefined test cases.

## Important Design Decision

The system triggers rollback only after two consecutive high-drift windows instead of immediately rolling back after one unusual window.

This helps prevent unnecessary model changes caused by temporary variations in incoming data.

## Trade-off

Waiting for two consecutive drift windows improves stability and reduces false rollback decisions. However, it introduces a delay before the system switches to the previous model.

## Conclusion

This project demonstrates how data drift monitoring, PSI calculation, automatic model rollback, and model verification can work together to improve the reliability of machine learning systems.

It provides a simple foundation for building more advanced model monitoring and recovery systems in production environments.

---

**Project:** ML05 – Model Drift and Rollback\
**Language:** Python\
**Repository:** [Model Drift and Rollback Mechanism](https://github.com/Sadhika-10/Model-Drift-and-Rollback-Mechanism)

