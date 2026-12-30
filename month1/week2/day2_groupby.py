import pandas as pd

df = pd.read_csv("../week1/summary.csv")

# derive gene name from filename
df["gene"] = df["file"].str.replace(".fasta", "", regex=False).str.upper()

print(df[["gene", "file", "length", "gc_content"]])

summary = df.groupby("gene").agg(
    n_records=("file", "count"),
    mean_length=("length", "mean"),
    max_length=("length", "max"),
    mean_gc=("gc_content", "mean"),
).reset_index()

print("\n--- grouped summary ---")
print(summary)

df_with_na = df.copy()
df_with_na.loc[0, "gc_content"] = None
df_with_na.loc[1, "length"] = None

print("\n--- with NA ---")
print(df_with_na)
print("\nAny NA:", df_with_na.isna().any().to_dict())

# drop NA rows
print("\n--- dropna ---")
print(df_with_na.dropna())

# fill NA with mean (numeric columns only)
print("\n--- fillna with mean ---")
df_filled = df_with_na.copy()
df_filled["gc_content"] = df_filled["gc_content"].fillna(
    df_filled["gc_content"].mean()
)
print(df_filled)

summary.to_csv("grouped_summary.csv", index=False)
print("\nSaved grouped_summary.csv")