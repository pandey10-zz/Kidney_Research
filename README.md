# Who has signs of kidney disease but doesn't know it?

As medical research relies more on technology, data has become one of the most important tools for training it, so that data has to be accurate and represent people correctly. I chose kidney disease because most people who have it don't know, and wrong labels in the data could make it even harder to find them. 

## Data

I used [CKD-NHANES 2021-2023](https://www.kaggle.com/datasets/alitaqishah/ckd-nhanes-2021-2023-staged-kidney-disease) from Kaggle, which is built from a CDC health survey. It has 11,933 people and 29 columns.

I also used the CDC's [kidney questionnaire](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/KIQ_U_L.htm) to see who had been told about kidney problems.

## What I found so far

Before using the data, I checked its labels against the medical guideline it cites.

- Only 198 of 1,873 adults labeled Stage 2 (11%) had a urine test showing a sign of kidney damage.
- All 5,607 people with an unknown stage were marked as having kidney disease.

This makes the data inaccurate, because people with no kidney score are counted as having the disease. A model trained on it could learn the wrong patterns and lead to mistakes and wrong assumptions in the medical field.

## My prediction

I think that people without diabetes are least likely to know they have kidney disease. Kidney disease often has no symptoms early on, so people usually find out from a test. Doctors are supposed to check the kidneys of people with diabetes regularly, but someone without it may never be tested.

### Age and income (written before looking at the results)

- **Age:** I think younger adults are less likely to know, because they do less checkups.
- **Income:** I think people with lower incomes are less likely to know, because they do not have the budget for resources and healthcare.

## Results

Out of 1,050 adults with signs of kidney disease, 86% said a doctor had never told them they had weak or failing kidneys.

| Group | People | Never told |
|---|---|---|
| Diabetes | 352 | 78% |
| No diabetes | 643 | 88% |

Based on these findings, my prediction was supported. 88% of people without diabetes had never been told, compared with 78% of people with diabetes, a gap of 10 percentage points.

The gap was statistically significant (0 of 1,000 random shuffles produced one as large, p < 0.01).

There is also uncertainty in this finding, because people with diabetes may simply get tested more often, and this data doesn't show who was tested by a doctor. So I can say the two are linked, but not that diabetes is the reason people know.

## Limits

- Each person was tested once, but a diagnosis needs signs lasting over 3 months.
- These numbers describe the people in this file, not the whole US.
- The significance test does not use the CDC's survey weights.

## Next steps

- [x] Relabel the data using the guideline
- [x] Add the CDC survey answers about who was told they have kidney problems
- [x] Compare people with and without diabetes
- [ ] Compare groups by age and income
