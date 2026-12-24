import csv


# Day 1 — Python basics
# Patient profile

patient_name = "Ayma"
age = 34
sex = "male"
fasting_glucose = 126
is_diabetic = fasting_glucose >= 126

print("Patient:", patient_name)
print("Age:", age)
print("Sex:", sex)
print("Fasting glucose:", fasting_glucose, "mg/dL")
print("Diabetic:", is_diabetic)

# Store results for 5 patients
patients = [
    {"name": "Ali", "age": 45, "glucose": 110},
    {"name": "Sara", "age": 52, "glucose": 140},
    {"name": "Reza", "age": 38, "glucose": 95},
    {"name": "Mina", "age": 61, "glucose": 155},
    {"name": "Omid", "age": 29, "glucose": 88},
]

for p in patients:
    print(p["name"], "→", p["glucose"])

# Classify patients by glucose level
for p in patients:
    if p["glucose"] >= 126:
        category = "diabetic"
    elif p["glucose"] >= 100:
        category = "prediabetic"
    else:
        category = "normal"
    print(f'{p["name"]}: {p["glucose"]} mg/dL → {category}')


def bmi(weight_kg, height_m):
    return round(weight_kg / (height_m ** 2), 1)

def bmi_category(bmi_value):
    if bmi_value < 18.5:
        return "underweight"
    elif bmi_value < 25:
        return "normal"
    elif bmi_value < 30:
        return "overweight"
    else:
        return "obese"

value = bmi(78, 1.78)
print("BMI:", value, "→", bmi_category(value))



with open("month1/week1/patients.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], row["age"], row["glucose"])


with open("month1/week1/example.fasta") as f:
    lines = f.readlines()

print("Number of lines:", len(lines))
print("First 5 lines:")
for line in lines[:5]:
    print(line.strip())