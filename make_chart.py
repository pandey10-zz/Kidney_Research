import pandas as pd
import matplotlib.pyplot as plt

adults = pd.read_csv("ckd_fixed.csv")
survey = pd.read_sas("KIQ_U_L.xpt")
merged = adults.merge(survey[["SEQN", "KIQ022"]], left_on="participant_id", right_on="SEQN")
signs = merged[(merged["new_label"] == "Signs of CKD") & (merged["KIQ022"].isin([1, 2]))].copy()
signs["never_told"] = signs["KIQ022"] == 2

diabetes = signs[signs["diabetes_diagnosed"]==1]
no_diabetes = signs[signs["diabetes_diagnosed"]==2]

names = ["Everyone","No diabetes", "Diabetes"]

percents = [
    signs["never_told"].mean()*100,
    no_diabetes["never_told"].mean()*100,
    diabetes["never_told"].mean()*100,
]

fig, ax = plt.subplots(figsize=(8, 3))
bars = ax.barh(names, percents, color="#257de0", height=0.6)
ax.bar_label(bars, fmt="%.0f%%", padding=4)
ax.invert_yaxis()
ax.set_xlim(0, 100)
ax.set_xlabel("Never told by a doctor (%)")
ax.set_title("Most adults with signs of kidney disease were never told")
ax.spines[["top", "right"]].set_visible(False)

fig.savefig("chart.png", dpi=200, bbox_inches="tight")
print("Saved chart.png")