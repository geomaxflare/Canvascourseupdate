# Part 1 - Creating Outcomes and Accuracy

### Purpose

"The model is 95 percent accurate" sounds reassuring, but it hides the questions that matter ethically: accurate at predicting *what*, and who is harmed by the other 5 percent? Martin Chapter 8 argues that analysts do not just measure outcomes; they create them through their choices. This page gives you the tools to ask the right questions about accuracy.

**After this page, you will be able to:** read a confusion matrix, explain the trade-off between false positives and false negatives, and identify who bears the cost of each type of error.

### Every prediction is a choice of outcome

Analysts decide what the model predicts (the **target variable**), and the target is often a measurable stand-in for what we really care about:

| What we care about | What gets measured | Gap |
| --- | --- | --- |
| Health need | Health care cost | Groups with less access to care look healthier (Module 5) |
| Job performance | Manager ratings | Ratings may reflect manager bias |
| Criminal behavior | Arrests | Arrests depend on where police patrol |
| Benefit fraud | Mismatches in records | Clerical errors look like fraud |

### The confusion matrix

A fraud model reviews 1,000 unemployment claims. 50 are actually fraudulent.

| | Model says fraud | Model says not fraud |
| --- | --- | --- |
| **Actually fraud (50)** | 40 (true positives) | 10 (false negatives) |
| **Actually not fraud (950)** | 95 (false positives) | 855 (true negatives) |

- **Accuracy** = (40 + 855) / 1,000 = **89.5%**
- **Precision** = 40 / (40 + 95) = **29.6%**: fewer than one in three people flagged is actually committing fraud.
- **False positive rate** = 95 / 950 = **10%** of honest claimants are wrongly flagged.

The model sounds accurate, but most flagged people are innocent. Whether that is acceptable depends on **what happens to them**. If a human reviews each flag, the cost is a delay. If benefits are cut off automatically, the cost falls on 95 honest people who may lose rent money.

### Case example: Michigan's automated fraud system

From 2013 to 2015, Michigan's unemployment agency used an automated system, MiDAS, to detect fraud and issue fraud determinations, often with little or no human review. Later reviews found that a large share of its fraud findings were wrong. People faced heavy penalties, seized tax refunds, and garnished wages. The state later settled a class action lawsuit brought by affected claimants. The lesson: **removing human review turned model errors into automatic punishments.**

### Who decides the threshold?

Lowering the threshold catches more fraud (fewer false negatives) but flags more innocent people (more false positives). This is a **value choice** about whose errors matter more, and it should be made openly by people accountable for the decision, not left to a default setting.

### Check your understanding

1. Using the confusion matrix above, how many honest claimants were wrongly flagged?
2. In a cancer screening test, which error is more costly, and why? How does that differ from a spam filter?
3. Why did removing human review make MiDAS's errors more harmful?
