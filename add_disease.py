import pandas as pd

# load dataset
df = pd.read_csv("data/Training.csv")

# remove duplicates if any
df.columns = df.columns.str.replace(r"\.\d+$", "", regex=True)
df = df.loc[:, ~df.columns.duplicated()]

cols = df.columns

# create empty row
def create_row(disease, symptoms):
    row = dict.fromkeys(cols, 0)
    row["prognosis"] = disease

    for s in symptoms:
        if s in row:
            row[s] = 1

    return row

# ---------------- ADD FLU ----------------
flu_symptoms = [
    "high_fever", "cough", "fatigue",
    "shivering", "chills", "headache"
]

flu_row = create_row("Flu", flu_symptoms)

# ---------------- ADD VIRAL FEVER ----------------
viral_symptoms = [
    "high_fever", "fatigue", "headache",
    "body_pain", "weakness"
]

viral_row = create_row("Viral Fever", viral_symptoms)

# append rows
df = pd.concat([df, pd.DataFrame([flu_row, viral_row])], ignore_index=True)

# save back
df.to_csv("data/Training.csv", index=False)

print("✅ Flu and Viral Fever added successfully!")