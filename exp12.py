EXPERIMENT 12: TECHNICAL GENERATION
     

import pandas as pd
from google.colab import files
from pathlib import Path

uploaded = files.upload()
filename=list(uploaded.keys())[0]
df = pd.read_csv(filename)

templates = {
    "CSV Data Analysis": '''import pandas as pd
def column_average(filename, column):
    data = pd.read_csv(filename)
    if column not in data.columns:
        raise ValueError("Column not found")
    values = pd.to_numeric(data[column], errors="coerce").dropna()
    if values.empty:
        raise ValueError("No numeric values available")
    return round(values.mean(), 2)
''',

    "Temperature Conversion": '''def celsius_to_fahrenheit(celsius):
    if not isinstance(celsius, (int, float)):
        raise TypeError("Temperature must be numeric")
    return round((celsius * 9 / 5) + 32, 2)
''',

    "Password Validation": '''def check_password(password):
    checks = {
        "Minimum 8 characters": len(password) >= 8,
        "Uppercase": any(c.isupper() for c in password),
        "Lowercase": any(c.islower() for c in password),
        "Digit": any(c.isdigit() for c in password),
        "Special character": any(not c.isalnum() for c in password)
    }

    for rule, passed in checks.items():
        print(rule, ":", "Pass" if passed else "Fail")

    return all(checks.values())
''',

    "List Statistics": '''def list_statistics(values):
    if not values:
        raise ValueError("List cannot be empty")

    return {
        "minimum": min(values),
        "maximum": max(values),
        "range": max(values) - min(values)
    }
''',

    "Text Analysis": '''import string

def analyze_text(text):
    cleaned = text.translate(
        str.maketrans("", "", string.punctuation)
    ).lower()

    words = cleaned.split()

    return {
        "total_words": len(words),
        "unique_words": len(set(words))
    }
'''
}

output_dir = Path("generated_technical_content")
output_dir.mkdir(exist_ok=True)

print("\n===== TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION =====")

for _, row in df.iterrows():

    topic = row["Topic"]
    code = templates[topic]

    explanation = (
        f"Topic: {topic}\n"
        f"Audience: {row['Audience']}\n"
        f"Task: {row['Task_Description']}\n"
        f"Requirements: {row['Requirements']}\n"
        f"Approach: Validate inputs, process data and present a clear result."
    )

    file_stem = row["Task_ID"].lower()

    (output_dir / f"{file_stem}.py").write_text(
        code,
        encoding="utf-8"
    )

    (output_dir / f"{file_stem}_notes.txt").write_text(
        explanation,
        encoding="utf-8"
    )

    print("\nTask ID:", row["Task_ID"], "| Topic:", topic)
    print("Python explanation:")
    print(explanation)
    print(
        "Saved:",
        f"{file_stem}.py",
        "and",
        f"{file_stem}_notes.txt"
    )

print(
    "\nTotal generated files:",
    len(list(output_dir.iterdir()))
)

print(
    "Template-based generation completed. No external LLM is called."
)
     
Upload widget is only available when the cell has been executed in the current browser session. Please rerun this cell to enable.
Saving experiment_12_technical_generation - experiment_12_technical_generation.csv to experiment_12_technical_generation - experiment_12_technical_generation (1).csv

===== TECHNICAL CONTENT AND PYTHON PROGRAM GENERATION =====

Task ID: G101 | Topic: CSV Data Analysis
Python explanation:
Topic: CSV Data Analysis
Audience: Beginner Python student
Task: Create a Python function to calculate the average of numeric values in a CSV column.
Requirements: Validate the column, ignore missing values and round the average to two decimals.
Approach: Validate inputs, process data and present a clear result.
Saved: g101.py and g101_notes.txt

Task ID: G102 | Topic: Temperature Conversion
Python explanation:
Topic: Temperature Conversion
Audience: Beginner Python student
Task: Generate a function to convert Celsius to Fahrenheit.
Requirements: Accept numeric input and use F = (C × 9/5) + 32.
Approach: Validate inputs, process data and present a clear result.
Saved: g102.py and g102_notes.txt

Task ID: G103 | Topic: Password Validation
Python explanation:
Topic: Password Validation
Audience: Intermediate Python student
Task: Generate a password-strength checker.
Requirements: Check length, uppercase, lowercase, digit and special character.
Approach: Validate inputs, process data and present a clear result.
Saved: g103.py and g103_notes.txt

Task ID: G104 | Topic: List Statistics
Python explanation:
Topic: List Statistics
Audience: Beginner Python student
Task: Generate a function to find minimum, maximum and range.
Requirements: Reject an empty list and return the three statistics.
Approach: Validate inputs, process data and present a clear result.
Saved: g104.py and g104_notes.txt

Task ID: G105 | Topic: Text Analysis
Python explanation:
Topic: Text Analysis
Audience: Beginner Python student
Task: Generate a function to count total and unique words.
Requirements: Normalize case and remove punctuation before counting.
Approach: Validate inputs, process data and present a clear result.
Saved: g105.py and g105_notes.txt

Total generated files: 10
Template-based generation completed. No external LLM is called.
