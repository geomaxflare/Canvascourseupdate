# Part 3 - Statistics and Data Management That Protect Privacy

### Purpose

Analysts often need detailed data and must protect the people in it. Course Outcome 5 asks you to list techniques that do both. This page explains each technique, works through examples, and shows how "anonymized" data has been re-identified, so that you can judge whether a method is strong enough.

**After this page, you will be able to:** list and explain the main privacy-protecting techniques, apply k-anonymity to a small table, and explain why removing names is not enough.

### Why removing names is not enough

- Latanya Sweeney (2000) estimated that 87 percent of the US population could likely be uniquely identified by just **5-digit ZIP code, gender, and date of birth**. She famously identified the Massachusetts governor's medical records in a "de-identified" state employee health data set by linking it with a voter list.
- In 2008, Arvind Narayanan and Vitaly Shmatikov showed that some users in the "anonymized" Netflix Prize data set could be identified by comparing their movie ratings with public reviews on IMDb.

Columns such as ZIP code, birth date, and gender are **quasi-identifiers**: not identifying alone, but identifying in combination.

### Techniques

| Technique | What it does | Strength | Limitation |
| --- | --- | --- | --- |
| **Data minimization** | Collect and keep only what is needed | Data you do not hold cannot leak | Must be decided at design time |
| **Access controls and encryption** | Limit who can see data; protect it in storage and transit | Essential security baseline | Does not protect against authorized misuse |
| **Pseudonymization** | Replace identifiers with codes or tokens | Reduces casual exposure | Still personal data under the GDPR; can be reversed if the key or method is exposed |
| **Generalization** | Replace precise values with ranges (age 34 becomes 30-39; ZIP 44035 becomes 440**) | Reduces uniqueness | Loses detail |
| **Suppression** | Remove rare values or small cells | Protects outliers | Loses data; can bias results |
| **Aggregation** | Publish only counts or averages, often with a minimum cell size | Simple and widely used | Small cells and repeated queries can still reveal individuals |
| **k-anonymity** | Every record matches at least k−1 others on quasi-identifiers | Measurable | Fails if everyone in a group shares the same sensitive value |
| **Differential privacy** | Adds carefully calibrated random noise so results are nearly the same whether or not any one person is included | Mathematical privacy guarantee | Reduces accuracy, especially for small groups |
| **Synthetic data** | Generates artificial records that mimic the statistical patterns of real data | Useful for testing and teaching | Can leak information if not generated carefully |

### Worked example: k-anonymity

Original data:

| ZIP | Age | Sex | Diagnosis |
| --- | --- | --- | --- |
| 44035 | 34 | F | Asthma |
| 44035 | 36 | F | Diabetes |
| 44052 | 51 | M | Asthma |
| 44053 | 57 | M | Heart disease |

Each row is unique on ZIP, age, and sex, so a neighbor who knows a woman aged 34 in ZIP 44035 learns her diagnosis.

Generalized data:

| ZIP | Age | Sex | Diagnosis |
| --- | --- | --- | --- |
| 4403* | 30-39 | F | Asthma |
| 4403* | 30-39 | F | Diabetes |
| 4405* | 50-59 | M | Asthma |
| 4405* | 50-59 | M | Heart disease |

Each combination of quasi-identifiers now appears twice, so the table is **2-anonymous**. If both women had asthma, the neighbor would still learn the diagnosis. That weakness is why stronger variants (such as l-diversity) require variety in sensitive values within each group.

### HIPAA de-identification

HIPAA allows two methods for de-identifying health data:

1. **Safe Harbor:** remove 18 types of identifiers, including names, most geographic units smaller than a state (the first three ZIP digits may be kept if that area has more than 20,000 people), all date elements except the year, phone numbers, email addresses, and Social Security numbers; and ages over 89 must be grouped. The organization must also have no actual knowledge that the remaining data could identify someone.
2. **Expert Determination:** a qualified expert applies statistical methods and documents that the risk of re-identification is very small.

### Differential privacy and the 2020 Census

The Census Bureau is legally required to keep individual responses confidential. After internal experiments showed that published 2010 Census tables could be used to reconstruct many individual records, the Bureau used **differential privacy** for 2020 Census data products. The Bureau sets a **privacy-loss budget**: more privacy means more noise; less noise means more accuracy. Some data users, especially those working with small towns and small groups, raised concerns about accuracy. This is the core trade-off of the technique, and a policy decision as much as a statistical one. See the Census Bureau's [Disclosure Avoidance and the 2020 Census](https://www.census.gov/programs-surveys/decennial-census/decade/2020/planning-management/process/disclosure-avoidance.html).

### Check your understanding

1. Why are ZIP code, birth date, and sex called quasi-identifiers?
2. Using the k-anonymity example, what further change would protect against the "both have asthma" problem?
3. Is pseudonymized data covered by the GDPR? Why or why not?
4. Who is affected most by the accuracy loss of differential privacy, and why?
