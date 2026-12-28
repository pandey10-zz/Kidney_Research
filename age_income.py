import pandas as pd

adults = pd.read_csv("ckd_fixed.csv")
survey = pd.read_sas("KIQ_U_L.xpt")
merged = adults.merge(survey[["SEQN", "KIQ022"]], left_on="participant_id", right_on="SEQN")
signs = merged[(merged["new_label"] == "Signs of CKD") & (merged["KIQ022"].isin([1, 2]))].copy()

signs["never_told"] = signs["KIQ022"] == 2

signs["age_group"] = pd.cut(signs["age"], bins = [19,39,59,80], labels=["20-39", "40-59", "60+"])
signs["income_group"] = pd.cut(signs["poverty_income_ratio"], bins = [0,1.3,3.5,5], labels=["Lower", "Middle", "Higher"])

print(signs.groupby("age_group")["never_told"].agg(["size","mean"]))
print(signs.groupby("income_group")["never_told"].agg(["size","mean"]))

def shuffle_test(column, group_a, group_b):
    two = signs[signs[column].isin([group_a,group_b])]

    def gap(groups):
        rates = two["never_told"].groupby(groups.astype(str).values).mean()
        return rates[group_a]-rates[group_b]
    real_gap = gap(two[column])
    count = 0
    for i in range(1000):
        shuffled = two[column].sample(frac=1, random_state = i)
        if abs(gap(shuffled)) >= abs(real_gap):
            count += 1
    print(group_a, "vs", group_b, "gap: ", round(real_gap, 3), "shuffles this big: ", count, "out of 1000")

shuffle_test("age_group","20-39", "60+")
shuffle_test("income_group", "Lower", "Higher")