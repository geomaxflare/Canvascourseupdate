# Part 2 - Data and Algorithms Are Not Neutral

### Purpose

People often describe data-driven decisions as "objective" because a computer made them. Chapter 1 of Martin argues the opposite: people make choices at every step, and those choices carry values. Learning to spot those choices is the first skill in ethical analysis.

**After this page, you will be able to:** identify the human choices built into a data set or algorithm and explain how those choices can favor some people over others.

### Where values enter

| Choice | What it looks like | Why it matters |
| --- | --- | --- |
| **What to collect** | A hiring system records years of continuous employment | People who took time off to care for family score lower |
| **How to categorize** | Forms offer a fixed list of race, gender, or job categories | People who do not fit the categories are miscounted or erased |
| **What to predict (the target)** | A model predicts health care *cost* as a stand-in for health care *need* | Groups that historically received less care look "healthier" than they are (Module 5) |
| **Which data to train on** | A model learns from past decisions | Past bias becomes future policy |
| **Where to set the threshold** | A loan is approved above a score of 650 | Moving the cutoff shifts who bears the errors |
| **What counts as success** | An app is optimized for time-on-app | Designs that keep users scrolling win, even if users are worse off |

### Worked example: race and ethnicity categories in federal data

You cleaned census data in an earlier course. The categories in that data were not handed down by nature; people chose them.

1. The federal government sets race and ethnicity categories through the Office of Management and Budget's Statistical Policy Directive No. 15 (SPD 15).
2. In March 2024, OMB revised SPD 15. The revision combines race and ethnicity into one question and adds a Middle Eastern or North African category. Before the change, many people of Middle Eastern or North African descent were counted as White.
3. **The value-laden choice:** which groups get their own category decides which communities can be counted, studied, and served by programs that rely on these statistics.
4. **The lesson for analysts:** before you analyze a column, ask who created the categories, when, and for what purpose, and who might be missing.

### Worked example: a model trained on past decisions

Suppose a company trains a model on ten years of its own hiring decisions to predict which applicants will be hired. If past hiring favored one group, the model learns to favor that group, even if no column directly records gender or race. Other columns, such as a club name, a college, or a ZIP code, can act as **proxies**. This is not a hypothetical risk; you will study a real case in Module 5.

### "Bias" has two meanings

- **Statistical bias:** a systematic error, such as a sample that over-represents one group.
- **Value-laden bias (Martin's focus):** a design that favors certain values, people, or outcomes. A model can be statistically accurate and still built around choices that disadvantage some people.

### Check your understanding

1. For the Titanic data you may have analyzed in an earlier course, name one value-laden choice in how the data was recorded or how the survival question was framed.
2. A city's 311 app sends repair crews where complaints are most frequent. Whose needs might this design under-serve?
3. Explain the difference between statistical bias and value-laden bias in your own words.
