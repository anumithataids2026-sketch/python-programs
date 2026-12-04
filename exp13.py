
     

import pandas as pd
import re
from google.colab import files

uploaded = files.upload()
filename=list(uploaded.keys())[0]
df = pd.read_csv(filename)


def tokenize(text):
    return set(re.findall(r"[a-zA-Z0-9]+", str(text).lower()))


def retrieve_material(query):
    query_words = tokenize(query)
    scores = []

    for _, row in df.iterrows():
        searchable_text = " ".join([
            row["Topic"],
            row["Concept"],
            row["Explanation"],
            row["Keywords"]
        ])

        material_words = tokenize(searchable_text)

        score = len(query_words & material_words) / max(len(query_words), 1)
        scores.append(score)

    best_index = scores.index(max(scores))

    if scores[best_index] == 0:
        return None, 0

    return df.iloc[best_index], scores[best_index]


def study_assistant(query):
    material, score = retrieve_material(query)

    if material is None:
        print("No matching material found. Try another concept.")
        return

    print("\n===== PERSONALIZED STUDY NOTES =====")
    print("Topic       :", material["Topic"])
    print("Concept     :", material["Concept"])
    print("Explanation :", material["Explanation"])
    print("Match score :", round(score * 100, 2), "%")

    print("\n===== QUICK QUIZ =====")
    print("Question    :", material["Quiz_Question"])
    print("Difficulty  :", material["Difficulty"])
    print("Answer      :", material["Answer"])


print(
    "Available concepts:",
    ", ".join(df["Concept"].tolist())
)

query = input("\nEnter a topic or concept to study: ")

study_assistant(query)

print("\nStudy assistant session completed.")
print(
    "Note: Matching is based on CSV keyword overlap, "
    "not a live Generative AI model."
)
     
Upload widget is only available when the cell has been executed in the current browser session. Please rerun this cell to enable.
Saving experiment_13_study_materials - experiment_13_study_materials.csv to experiment_13_study_materials - experiment_13_study_materials (1).csv
Available concepts: Functions, Lists, Machine Learning, Neural Networks, Data Cleaning, Data Visualization

Enter a topic or concept to study: Functions, lists, Machine Learning, Neural Networks, Data Cleaning, Data Visualization

===== PERSONALIZED STUDY NOTES =====
Topic       : Artificial Intelligence
Concept     : Machine Learning
Explanation : Machine learning is a branch of AI in which systems learn patterns from data to make predictions or decisions.
Match score : 33.33 %

===== QUICK QUIZ =====
Question    : What do machine learning systems learn from?
Difficulty  : Easy
Answer      : Data

Study assistant session completed.
Note: Matching is based on CSV keyword overlap, not a live Generative AI model.
