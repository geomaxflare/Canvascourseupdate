# DATA 130 Ethical and Legal Framework of Big Data: course outline (DRAFT)

Canvas shell: Common Course 100197 (unpublished). 3 credits, semester (spring), 8 modules of about two weeks each.

Status: all eight modules drafted in `modules/` (approved map; case analysis only, no discussions; exams as Canvas quizzes). Built unpublished in course 100197 on 2026-12-01 with `python3 build_course.py 100197 data130/modules --groups data130/groups.json` and verified by reading back.

Textbook: Kirsten Martin, *Ethics of Data and Analytics: Concepts and Cases* (Routledge/Auerbach, 2022).
This replaces Kalyvas and Overly, *Big Data: A Business and Legal Guide* (CRC, 2015), which is the book in the official outline.
Chapter titles were confirmed through search listings (Routledge, Perlego, library catalog). The readings and cases inside each
chapter still need to be checked against the instructor's copy.

Martin's book covers ethics. Legal topics in the official outline (privacy statutes, GDPR, antitrust, licensing, e-discovery,
security frameworks) are supplemented with free primary sources: the GDPR text, FTC guidance, HHS HIPAA pages, NIST
Cybersecurity Framework 2.0, NIST Privacy Framework, and Census Bureau material on differential privacy.

## Grade weights (from the official outline)

| Element | Weight |
| --- | --- |
| Assignments (module case analyses) | 25% |
| In-class exam (midterm, after Module 4) | 25% |
| Research paper and presentation (milestones in Modules 2, 4, 6, 8) | 25% |
| Final exam | 25% |

## Modules

| # | Module | Martin chapters | Supplementary (legal) | Topical outline items | Outcomes |
| --- | --- | --- | --- | --- | --- |
| 1 | What Big Data Is and Why Values Are Built In | Intro, Ch 1 Value-Laden Biases in Data Analytics | — | Introduction to Big Data | 1 |
| 2 | Ethical Theories as Tools for Analysis | Ch 2 Ethical Theories and Data Analytics | — | (framework used all term) | 1, 4 |
| 3 | Privacy and the Law: US and EU | Ch 3 Privacy, Data, and Shared Responsibility | FTC Act Sec. 5, HIPAA, COPPA, state laws (CCPA/CPRA, Ohio data breach law); GDPR principles and rights | Privacy Issues; Federal and State Privacy Laws | 1, 7 |
| 4 | Surveillance, Power, and Data Partners | Ch 4 Surveillance and Power; Ch 5 The Purpose of the Corporation and Data Analytics | Data broker and vendor contracts, data licensing terms, antitrust and data concentration (FTC/DOJ) | Vendor and Business Partner Relationships; Licensing Big Data; Antitrust Laws | 2, 3 |
| 5 | Fairness, Discrimination, and Industry Impact | Ch 6 Fairness and Justice; Ch 7 Discrimination and Data Analytics | EEOC guidance on AI in hiring, insurance rating and unfair discrimination, health care data | Big Data and Human Resources; Impact on Insurance | 4 |
| 6 | Accuracy, Manipulation, and Statistics That Protect Privacy | Ch 8 Creating Outcomes and Accuracy; Ch 9 Gamification, Manipulation | FTC dark patterns report; de-identification (HIPAA Safe Harbor), k-anonymity, differential privacy in the 2020 Census | Using Statistics to Protect Privacy | 5 |
| 7 | Transparency, Accountability, Security, and Risk | Ch 10 Transparency and Accountability | NIST CSF 2.0, NIST Privacy Framework, risk assessment steps, breach notification, litigation holds and e-discovery | Information Security and Compliance; Risk Assessment; Legal Discovery | 6, 8 |
| 8 | AI, Research, and Corporate Responsibility | Ch 11 Ethics, AI, Research, and Corporations | EU AI Act overview, NIST AI RMF | (synthesis) | all |

## Each module (TILT)

- Overview page (DesignPLUS template): Purpose, Task, Criteria, readings tied to chapter sections, checklist.
- One or two content pages with a worked example (a case analyzed step by step with a Module 2 ethical theory).
- Case analysis assignment (rubric): apply a theory and a legal source to one of the chapter's cases.
- Research project milestone where scheduled: M2 topic proposal, M4 annotated sources, M6 draft, M8 final paper and recorded presentation.
