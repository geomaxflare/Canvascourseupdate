# Part 1 - What Fairness Means

### Purpose

Everyone agrees that algorithms should be fair, but there are several reasonable definitions of fairness, and they can contradict each other. An analyst who cannot name which definition a system meets cannot defend it. This page connects Martin's discussion of justice (Chapter 6) to measurable definitions.

**After this page, you will be able to:** distinguish distributive and procedural justice, define three statistical fairness criteria, and explain why a model usually cannot satisfy all of them at once.

### Two kinds of justice

| Type | Question | Data example |
| --- | --- | --- |
| **Distributive justice** | Are benefits and burdens fairly shared? | Who receives loans; who bears the cost of model errors |
| **Procedural justice** | Was the process fair, transparent, and open to challenge? | Can applicants learn why they were rejected and appeal? |

### Statistical fairness criteria

Imagine a model that predicts whether a person will repay a loan. Compare Group A and Group B.

| Criterion | Requires | Plain language |
| --- | --- | --- |
| **Demographic parity** | Equal approval rates across groups | Each group gets approved at the same rate |
| **Equal error rates** (equalized odds) | Equal false positive and false negative rates across groups | The model makes the same kinds of mistakes for each group |
| **Calibration** | A given score means the same probability of repayment in each group | "70 percent likely to repay" is equally true for both groups |

### Why they conflict: the COMPAS debate

COMPAS is a commercial tool that scores criminal defendants' risk of reoffending. In 2016, *ProPublica* analyzed scores in Broward County, Florida, and reported that Black defendants who did **not** reoffend were much more likely than White defendants to have been labeled higher risk; the false positive rates were unequal. The company that made COMPAS responded that the scores were **calibrated**: at each score, Black and White defendants reoffended at similar rates.

Both claims could be true at once. Researchers (Kleinberg, Mullainathan, and Raghavan, 2016; Chouldechova, 2017) showed mathematically that when two groups have different underlying rates of the outcome, a model generally **cannot** be both calibrated and have equal error rates. Choosing a fairness definition is therefore an **ethical choice**, not a technical one.

### Worked example: comparing error rates

A hiring screen evaluates 100 applicants from each of two groups. "Qualified" means the person later succeeded in the job.

| | Group A | Group B |
| --- | --- | --- |
| Qualified applicants | 50 | 50 |
| Qualified applicants the model **rejected** (false negatives) | 5 | 15 |
| False negative rate | 5 / 50 = 10% | 15 / 50 = 30% |

Qualified people in Group B are rejected three times as often. Even if the model's overall accuracy is high, the burden of its errors falls on Group B. The justice lens asks whether that is acceptable, and Part 2 shows when it may be illegal.

### Check your understanding

1. Which fairness criterion did ProPublica's analysis focus on, and which did the company's response focus on?
2. Why is choosing a fairness criterion an ethical decision rather than only a technical one?
3. In the worked example, what is the false negative rate ratio between the groups?
