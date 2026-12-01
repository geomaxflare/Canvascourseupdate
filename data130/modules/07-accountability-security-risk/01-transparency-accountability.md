# Part 1 - Transparency and Accountability

### Purpose

People affected by data-driven decisions often cannot see how those decisions were made, and organizations sometimes blame "the algorithm" when things go wrong. Martin Chapter 10 argues that organizations remain accountable for the systems they build and buy. This page covers what transparency requires and the legal rights that support it.

**After this page, you will be able to:** distinguish transparency from accountability, identify legal rights to notice and explanation in the US and EU, and describe documentation practices that support accountability.

### Transparency versus accountability

| Concept | Question | Example |
| --- | --- | --- |
| **Transparency** | Can affected people and overseers understand what the system does and why? | Notice that an algorithm was used; the main reasons for a decision |
| **Accountability** | Who is answerable for the system's outcomes, and what happens when it causes harm? | A named owner; audits; a way to appeal; consequences for failures |

Transparency is not the same as publishing code. A list of the main factors behind a credit denial helps an applicant more than thousands of lines of code. And transparency without accountability ("we told you") does not fix harm.

### Legal rights to notice and explanation

| Jurisdiction | Right |
| --- | --- |
| **US credit (ECOA and FCRA)** | Adverse action notices stating the specific principal reasons for denial, including when complex models are used |
| **US employment (NYC Local Law 144)** | Notice to candidates that an automated tool is used, and published bias audit results |
| **EU (GDPR Articles 13 to 15 and 22)** | Information about the existence of automated decision-making and meaningful information about the logic involved; the right not to be subject to solely automated decisions with legal or similarly significant effects, with exceptions and safeguards, including the right to human intervention and to contest the decision |
| **EU AI Act** | Transparency duties, such as telling people they are interacting with an AI system, and documentation requirements for high-risk systems (Module 8) |

### Documentation that supports accountability

- **Datasheets for data sets:** where the data came from, who is in it, and known gaps.
- **Model cards:** what a model is for, how it performs for different groups, and where it should not be used.
- **Decision logs and audit trails:** who approved deployment and on what evidence.
- **Algorithmic impact assessments and audits:** structured reviews before and after deployment, by internal teams or independent auditors.

### The "many hands" problem

When a vendor builds a model, a client configures it, and a manager acts on it, each can claim someone else is responsible. Accountability requires deciding in advance who owns each part, which is exactly what contracts (Module 4) and governance frameworks (Part 2) are for.

### Check your understanding

1. A bank denies a loan using a machine learning model. What must the applicant be told under US law?
2. Explain why publishing a model's source code may not make it transparent to the people it affects.
3. Who should be accountable when a vendor's hiring model produces adverse impact: the vendor, the employer, or both? Why?
