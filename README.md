# Student Performance Analysis using Python

A beginner-friendly Python project that analyses an illustrative student marks dataset using **Pandas** and **Matplotlib**.

## Features

- Reads student marks from a CSV file.
- Calculates each student's average marks.
- Classifies results as `Pass` or `Needs Improvement` using a 40% average threshold.
- Displays the overall class average and highest/lowest averages.
- Calculates subject-wise average marks.
- Saves the processed results and a bar chart in an `output` folder.

## Technologies

- Python
- Pandas
- Matplotlib

## Project structure

```text
student-performance-analysis/
├── main.py
├── student_scores.csv
├── requirements.txt
└── README.md
```

The `output` folder is created automatically when the program runs.

## How to run

1. Install Python 3.
2. Open a terminal in this project folder.
3. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the program:

   ```bash
   python main.py
   ```

## Dataset

`student_scores.csv` contains illustrative sample marks for 10 fictional students in Maths, Science and English. It is sample data, not real student records.

## What I learned

This project is intended as a small practice exercise in reading CSV files, working with tabular data, calculating summary statistics, applying conditional logic and creating a basic visualisation.

## Possible improvements

- Add more subjects and records.
- Allow users to enter marks interactively.
- Compare performance across multiple tests.
- Add data validation for missing or invalid marks.
