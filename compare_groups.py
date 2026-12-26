import pandas as pd

adults = pd.read_csv("ckd_fixed.csv")
survey = pd.read_sas("KIQ_U_L.xpt")
merged = adults.merge(survey[["SEQN", "KIQ022"]], left_on="participant_id", right_on="SEQN")
signs = merged[(merged["new_label"] == "Signs of CKD") & (merged["KIQ022"].isin([1, 2]))].copy()

signs["never_told"] = signs["KIQ022"] == 2
signs["diabetes"] = signs["diabetes_diagnosed"].map({1: "Diabetes", 2: "No diabetes", 3: "Borderline"})

print(signs.groupby("diabetes")["never_told"].agg(["size", "mean"]))

two = signs[signs["diabetes"].isin(["Diabetes", "No diabetes"])]

def gap(groups):
    rates = two["never_told"].groupby(groups.values).mean()
    return rates["No diabetes"] - rates["Diabetes"]

real_gap = gap(two["diabetes"])

count = 0
for i in range(1000):
    shuffled = two["diabetes"].sample(frac=1, random_state=i)
    if abs(gap(shuffled)) >= real_gap:
        count += 1

print("Real gap:", round(real_gap, 3))
print("Shuffles with a gap this big:", count, "out of 1000")