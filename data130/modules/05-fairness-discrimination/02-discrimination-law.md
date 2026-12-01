# Part 2 - Discrimination and the Law

### Purpose

Some unfair outcomes are also illegal. US anti-discrimination law was written long before machine learning, but it applies to decisions made with algorithms. This page explains the legal concepts and a simple test you can run on data, connecting Martin Chapter 7 to practice.

**After this page, you will be able to:** distinguish disparate treatment from disparate impact, explain proxy discrimination, apply the four-fifths rule, and identify the laws that protect against discrimination in key areas.

### Two legal theories

| Theory | Meaning | Algorithm example |
| --- | --- | --- |
| **Disparate treatment** | Intentionally treating someone differently because of a protected characteristic | A model that uses gender as an input to lower scores |
| **Disparate impact** | A neutral-seeming practice that disproportionately harms a protected group and is not justified by business necessity, or where a less discriminatory alternative exists | A model that never sees race but relies on ZIP code, producing much lower approval rates for a protected group |

**Proxy discrimination:** removing a protected attribute from a model does not prevent discrimination if other variables (ZIP code, school, first name, gaps in employment, shopping patterns) are correlated with it. With big data, there are often many such proxies.

### Key US laws

| Area | Law | Protected characteristics include |
| --- | --- | --- |
| Employment | Title VII of the Civil Rights Act of 1964; Age Discrimination in Employment Act; Americans with Disabilities Act | Race, color, religion, sex, national origin; age 40+; disability |
| Credit | Equal Credit Opportunity Act (ECOA) | Race, color, religion, national origin, sex, marital status, age, receipt of public assistance |
| Housing | Fair Housing Act | Race, color, religion, sex, national origin, familial status, disability |
| Insurance | State insurance laws prohibiting "unfair discrimination" | Varies by state |

Credit decisions also require **adverse action notices** with specific reasons for a denial (ECOA and FCRA). The Consumer Financial Protection Bureau has stated that lenders must give specific reasons even when they use complex algorithms.

### The four-fifths rule

Federal guidelines on employee selection (29 CFR 1607.4(D)) use a rule of thumb: if one group's selection rate is **less than four-fifths (80 percent)** of the highest group's rate, that is generally regarded as evidence of adverse impact.

**Worked example.** An automated resume screen advances applicants to interviews:

| Group | Applicants | Advanced | Selection rate |
| --- | --- | --- | --- |
| Men | 400 | 120 | 120 / 400 = 30% |
| Women | 300 | 60 | 60 / 300 = 20% |

Impact ratio = 20% / 30% = **0.67**, which is below 0.80. The screen shows evidence of adverse impact against women. The employer would need to investigate and either justify the screen as job-related and consistent with business necessity or adopt a less discriminatory alternative.

The four-fifths rule is a screening test, not a final legal judgment; small samples and statistical significance also matter.

### The legal landscape is shifting

- In January 2025, the US Equal Employment Opportunity Commission (EEOC) removed its technical assistance documents on AI in hiring from its website. The underlying laws, Title VII and the ADA, did not change, and employers remain responsible for discriminatory results of tools they use, including tools built by vendors.
- Some states and cities have acted on their own. New York City's Local Law 144 (enforced since July 2023) requires bias audits and notices for automated employment decision tools. Illinois amended its Human Rights Act, effective January 1, 2026, to address discriminatory use of AI in employment decisions.

### Check your understanding

1. Is a model that excludes race but uses ZIP code safe from discrimination claims? Explain.
2. Group X has a selection rate of 45% and Group Y 40%. Does the four-fifths rule indicate adverse impact? Show your calculation.
3. Why did the EEOC's removal of its AI guidance not remove employers' legal obligations?
