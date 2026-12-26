import pandas as pd

df = pd.read_csv("CKD_NHANES_2021_2023.csv")
adults = df[df["age"] >= 18].copy()

print("Adults: ", len(adults))

def label_ckd(person):
    egfr = person["egfr"]
    acr = person["albumin_creatinine_ratio"]

    if egfr < 60 or acr >= 30:
        return "Signs of CKD"
    if pd.isna(egfr) or pd.isna(acr):
        return "Unknown"
    return "No signs"

adults["new_label"] = adults.apply(label_ckd, axis = 1)

print(adults["new_label"].value_counts())
print(pd.crosstab(adults["ckd_present"], adults["new_label"]))

adults.to_csv("ckd_fixed.csv", index = False)

