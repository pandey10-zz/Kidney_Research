import pandas as pd

adults = pd.read_csv("ckd_fixed.csv")
survey = pd.read_sas("KIQ_U_L.xpt")

merged = adults.merge(survey[["SEQN", "KIQ022"]], left_on="participant_id",right_on="SEQN")

signs = merged[(merged["new_label"] == "Signs of CKD") & (merged["KIQ022"].isin([1,2]))]

print("Adults with signs who answered: ", len(signs))
print(signs["KIQ022"].value_counts())

unaware = (signs["KIQ022"] == 2).mean() * 100
print("Never told (%):", round(unaware, 1))