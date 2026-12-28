# Who has signs of kidney disease but doesn't know it?

As medical research relies more on technology, data has to be accurate and represent people correctly. I checked a public kidney disease dataset against the medical guideline it cites, fixed its labels, and looked at who had never been told by a doctor.

## Main findings

- About 4 in 5 adults the dataset marked as having kidney disease weren't supported by its own test results.
- 86% of adults with signs of kidney disease had never been told.
- People without diabetes were less likely to know (88% never told, compared with 78% of people with diabetes).
- I found no clear difference by income.

These results describe the people in this file, not the whole US, and are based on one test per person.

## Run it

Install the tools with `pip install pandas matplotlib`, then run `fix_labels.py` first, because the later scripts use the file it makes.

## Data

- [CKD-NHANES 2021-2023](https://www.kaggle.com/datasets/alitaqishah/ckd-nhanes-2021-2023-staged-kidney-disease) from Kaggle
- [CDC kidney questionnaire](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/KIQ_U_L.htm)

![Bar chart: 86% of adults with signs of kidney disease were never told](chart.png)