# Case Analysis 5 - A Health Care Algorithm That Underestimated Need

### Purpose

This case shows how a model can discriminate without using race as an input, through the choice of what it predicts. It supports Course Outcome 4 (how big data issues differ among industries, here health care) and connects Martin's Chapters 6 and 7 to a real, peer-reviewed study.

**Skills you will practice:** identifying proxy discrimination, applying fairness definitions, and recommending fixes that address root causes.

### The case

Health systems use commercial algorithms to identify patients with complex needs for "high-risk care management" programs that provide extra nurses and attention. In 2019, Ziad Obermeyer and colleagues published a study in *Science* of one widely used algorithm. The algorithm predicted future **health care costs** and used them as a stand-in for health **need**. Because less money had historically been spent on Black patients than on White patients with the same level of illness, due in part to unequal access to care, the algorithm assigned Black patients lower risk scores than equally sick White patients. As a result, fewer Black patients were referred to the extra-care program. The researchers showed that changing the prediction target to measures of health, rather than cost alone, greatly reduced the bias, and they worked with the algorithm's maker on improvements.

Source: Ziad Obermeyer, Brian Powers, Christine Vogeli, and Sendhil Mullainathan, ["Dissecting racial bias in an algorithm used to manage the health of populations,"](https://www.science.org/doi/10.1126/science.aax2342) *Science* 366, no. 6464 (2019): 447-453.

### Task

Write a case analysis of 1,000 to 1,300 words using the six steps:

1. **Facts** and 2. **Issue**.
3. **Stakeholders:** at least five, including the algorithm vendor and the hospitals that bought it.
4. **Ethical analysis:**
   - Explain how the choice of target variable built a value-laden bias into the model (Module 1, Martin Chapter 1).
   - Which fairness definition from Part 1 did the algorithm fail? Explain using the facts.
   - Apply the justice lens and Martin Chapter 6 or 7.
5. **Legal analysis:** discuss disparate impact as it might apply here, and explain why it can be hard to bring a legal claim when patients do not know an algorithm was used. Compare this health care case with how the same issue would be handled in hiring (Part 2) or insurance (Part 3).
6. **Recommendation:** give at least three steps that the vendor **and** the hospitals should take, including how they would test for this problem before and after deployment.

**What to submit:** one Word or PDF document with headings and citations.

### Criteria for Success (20 points)

| Criterion | Full credit (4) | Partial credit (2) | No credit (0) |
| --- | --- | --- | --- |
| **Facts, issue, and stakeholders** | Accurate; five or more stakeholders | Errors or fewer stakeholders | Missing |
| **Target variable and fairness** | Clearly explains the cost-for-need proxy and names the fairness criterion that failed | Partly explained | Missing |
| **Ethical analysis** | Justice lens and Martin Chapter 6 or 7 applied to specific facts | General discussion | Missing |
| **Legal analysis and industry comparison** | Disparate impact explained; enforcement barriers identified; meaningful comparison with another industry | Partly addressed | Missing |
| **Recommendation and writing** | Three or more specific steps for both parties, including testing; organized; cited; 1,000 to 1,300 words | Vague or only one party addressed | Missing |
