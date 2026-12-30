import pandas as pd

fasta = pd.read_csv("../week1/summary.csv")
patients = pd.read_csv("../week1/patients.csv")

fasta["gene"] = fasta["file"].str.replace(".fasta", "", regex=False).str.upper()

print("FASTA rows:", len(fasta))
print("Patient rows:", len(patients))
print("\nFASTA columns:", fasta.columns.tolist())
print("Patient columns:", patients.columns.tolist())

# add a shared key for demonstration
fasta["sample_id"] = ["S1", "S2", "S3"]
patients["sample_id"] = ["S1", "S2", "S3", "S4", "S5"]

merged_inner = pd.merge(fasta, patients, on="sample_id", how="inner")
merged_left  = pd.merge(fasta, patients, on="sample_id", how="left")
merged_outer = pd.merge(fasta, patients, on="sample_id", how="outer")

print("\n--- inner ---")
print(merged_inner[["sample_id", "gene", "length", "name", "age", "glucose"]])

print("\n--- left ---")
print(merged_left[["sample_id", "gene", "name"]])

print("\n--- outer ---")
print(merged_outer[["sample_id", "gene", "name"]])

merged_inner.to_csv("merged_clinical.csv", index=False)
print("\nSaved merged_clinical.csv")