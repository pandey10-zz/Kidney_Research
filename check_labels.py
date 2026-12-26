import pandas as pd

df = pd.read_csv("CKD_NHANES_2021_2023.csv")

print(df["ckd_stage"].value_counts(dropna=False))

stage2 = df[(df["ckd_stage"] == "Stage 2 (Mildly Decreased)") & (df["age"] >= 18)]

acr = stage2["albumin_creatinine_ratio"]

print("Adults labeled Stage 2: ", len(stage2))
print("Damage sing (30+): ", (acr >= 30).sum())
print("No damage sign (under 30): ", (acr < 30).sum()/len(stage2) * 100)
print("Missing: ", acr.isna().sum())
print("\nRows = stage, columns = does the file say they have CKD? (0 = no, 1 = yes)")
print(pd.crosstab(df["ckd_stage"], df["ckd_present"]))