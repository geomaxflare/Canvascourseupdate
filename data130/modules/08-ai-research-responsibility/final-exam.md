# Final Exam (Cumulative)

## Settings

- points_per_question: 2
- time_limit_minutes: 120
- allowed_attempts: 1
- shuffle_answers: true
- group: Final Exam

## Instructions

This exam is cumulative, with emphasis on Modules 5 to 8: fairness and discrimination, industry impacts, accuracy and manipulation, privacy-protecting techniques, security frameworks and risk assessment, legal discovery, research ethics, and AI regulation. It has 35 objective questions (2 points each) and 2 short essays (15 points each), for 100 points. You have 120 minutes and one attempt. You may use your textbook and notes, but you must work alone.

## Questions

### multiple_choice
Which fairness criterion requires that a score mean the same probability of the outcome in every group?
- [ ] Demographic parity
- [ ] Equal error rates
- [x] Calibration
- [ ] Data minimization

### multiple_choice
In the COMPAS debate, ProPublica's analysis focused mainly on which issue?
- [x] Unequal false positive rates between Black and White defendants
- [ ] Whether the tool was calibrated
- [ ] Whether the tool used race as an input
- [ ] The cost of the software

### multiple_choice
Research by Kleinberg and colleagues and by Chouldechova showed that, when groups have different underlying rates of the outcome:
- [ ] Any model can satisfy all fairness criteria with enough data
- [x] A model generally cannot be both calibrated and have equal error rates across groups
- [ ] Demographic parity always implies calibration
- [ ] Fairness cannot be measured

### multiple_choice
A model never uses race, but relies heavily on ZIP code and produces much lower approval rates for a protected group, with no business necessity. Which legal theory best fits?
- [ ] Disparate treatment
- [x] Disparate impact
- [ ] Function creep
- [ ] Monopolization

### multiple_choice
An automated screen advances 30% of men and 21% of women. What is the impact ratio, and what does the four-fifths rule indicate?
- [ ] 0.90; no adverse impact
- [x] 0.70; evidence of adverse impact
- [ ] 0.80; exactly at the threshold, so no adverse impact
- [ ] 1.43; adverse impact against men

### true_false
When the EEOC removed its AI hiring guidance from its website in January 2025, employers were no longer responsible under Title VII for discriminatory results of AI hiring tools.
- [ ] True
- [x] False

### multiple_choice
Which law requires lenders to give applicants the specific principal reasons for a credit denial, even when complex models are used?
- [x] Equal Credit Opportunity Act (with the Fair Credit Reporting Act for consumer reports)
- [ ] HIPAA
- [ ] COPPA
- [ ] Clayton Act

### multiple_choice
What does New York City Local Law 144 require of employers using automated employment decision tools?
- [ ] A ban on all AI in hiring
- [x] Bias audits and notices to candidates
- [ ] Registration with the FTC
- [ ] GDPR compliance

### multiple_choice
Colorado SB21-169 (2021) addresses which industry's use of external consumer data and algorithms?
- [ ] Health care
- [x] Insurance
- [ ] Manufacturing
- [ ] Education

### multiple_choice
In the Obermeyer et al. (2019) study, why did the care-management algorithm underestimate Black patients' needs?
- [ ] It used race as an input and lowered scores directly
- [x] It predicted health care costs, and less had historically been spent on Black patients with the same level of illness
- [ ] It was trained on too little data
- [ ] Hospitals entered incorrect data on purpose

### multiple_answers
Which are examples of issues especially important in manufacturing? Select all that apply.
- [x] Worker wearables that track motion and fatigue
- [x] Ownership and licensing of machine and IoT sensor data
- [x] Sharing quality data with suppliers
- [ ] HIPAA business associate agreements for all factory data

### multiple_choice
A fraud model flags 135 claims, of which 40 are actually fraudulent. What is its precision?
- [ ] 89.5%
- [x] About 30%
- [ ] 40%
- [ ] 10%

### multiple_choice
Michigan's MiDAS unemployment system is a lesson that:
- [ ] Automated systems should never be used by governments
- [x] Removing human review can turn model errors into automatic punishments
- [ ] Fraud never occurs in unemployment claims
- [ ] Accuracy is the only measure that matters

### multiple_choice
Which test best distinguishes a nudge from manipulation?
- [ ] Whether the company earns more money
- [x] Whether the design would still work if the person fully understood it
- [ ] Whether the design uses color
- [ ] Whether the design was A/B tested

### multiple_choice
One click to subscribe, but a phone call during business hours to cancel, is which dark pattern?
- [ ] Confirmshaming
- [ ] Disguised ad
- [x] Hard to cancel ("roach motel")
- [ ] Drip pricing

### multiple_choice
In the 2022 Epic Games settlement, which law did the FTC use for the dark pattern claims?
- [ ] COPPA
- [x] Section 5 of the FTC Act
- [ ] The Sherman Act
- [ ] HIPAA

### multiple_choice
Sweeney's research showed that a large share of the US population could likely be uniquely identified by which combination?
- [ ] Name and email address
- [x] 5-digit ZIP code, gender, and date of birth
- [ ] Social Security number alone
- [ ] Phone number and city

### multiple_choice
Columns such as ZIP code, birth date, and sex, which identify people in combination, are called:
- [ ] Direct identifiers
- [x] Quasi-identifiers
- [ ] Special categories
- [ ] Target variables

### multiple_choice
A table is 3-anonymous when:
- [ ] Three columns have been removed
- [x] Every combination of quasi-identifier values appears in at least three records
- [ ] Three people have reviewed it
- [ ] Noise has been added three times

### multiple_choice
Why did MD5 hashing fail to protect taxi medallion numbers in the 2014 New York City data release?
- [ ] MD5 is an encryption method with a public key
- [x] Medallion numbers have a short, known format, so every possible number could be hashed and matched
- [ ] The city published the original numbers alongside the hashes
- [ ] Hashing removes all information

### multiple_choice
What is the main trade-off of differential privacy, as seen in the 2020 Census?
- [ ] It is slower to compute
- [x] More privacy requires more noise, which reduces accuracy, especially for small areas and groups
- [ ] It cannot be used with tables
- [ ] It requires collecting more data

### multiple_choice
Under the HIPAA Safe Harbor method, which item may be kept?
- [ ] Full date of birth
- [ ] Street address
- [x] The year of an event
- [ ] Email address

### multiple_choice
Which function was added in NIST Cybersecurity Framework 2.0?
- [ ] Identify
- [ ] Protect
- [x] Govern
- [ ] Recover

### multiple_choice
Sending breach notification letters to affected customers is part of which NIST CSF function?
- [ ] Identify
- [ ] Protect
- [ ] Detect
- [x] Respond

### multiple_choice
In a risk assessment, a weakness that a threat can exploit is called a:
- [ ] Asset
- [x] Vulnerability
- [ ] Control
- [ ] Impact

### multiple_choice
A company buys cyber insurance to cover the cost of a possible breach. Which risk response is this?
- [ ] Avoid
- [ ] Accept
- [ ] Mitigate
- [x] Transfer

### multiple_choice
A risk has likelihood 2 and impact 3 on a 1-to-3 scale. Using likelihood × impact, what is its score?
- [ ] 5
- [x] 6
- [ ] 9
- [ ] 1.5

### multiple_choice
When does GDPR Article 35 require a data protection impact assessment?
- [ ] For every spreadsheet containing names
- [x] Before processing likely to result in a high risk to people's rights and freedoms
- [ ] Only after a breach
- [ ] Only for government agencies

### multiple_choice
When does the duty to preserve electronically stored information for litigation begin?
- [ ] When a lawsuit is filed
- [ ] When a judge orders it
- [x] When litigation is reasonably anticipated
- [ ] After discovery requests are served

### multiple_choice
Under FRCP Rule 37(e), what may happen if a party intentionally destroys ESI to deprive the other side of it?
- [ ] Nothing, if the deletion followed company policy
- [x] The court may instruct the jury to presume the information was unfavorable, or even end the case
- [ ] The other side must pay the cost of recovering it
- [ ] The case automatically moves to state court

### multiple_choice
Which Belmont principle is most directly connected to informed consent?
- [x] Respect for persons
- [ ] Beneficence
- [ ] Justice
- [ ] Accountability

### multiple_choice
Why did the federal Common Rule generally not require IRB review of Facebook's 2012 emotional contagion experiment?
- [ ] The experiment involved fewer than 1,000 people
- [x] The Common Rule applies to research conducted or funded by federal agencies, and Facebook's experiment was private company research
- [ ] Social media data is exempt from all research rules
- [ ] The experiment took place outside the United States

### multiple_choice
Under the EU AI Act, an AI system used to screen job applicants is classified as:
- [ ] Unacceptable risk (prohibited)
- [x] High risk
- [ ] Limited risk
- [ ] Minimal risk

### multiple_choice
Which are the four functions of the NIST AI Risk Management Framework?
- [ ] Identify, Protect, Detect, Respond
- [x] Govern, Map, Measure, Manage
- [ ] Plan, Do, Check, Act
- [ ] Collect, Store, Analyze, Share

### multiple_choice
Which statement best describes the US approach to AI regulation compared with the EU's?
- [ ] The US has a single comprehensive AI law stricter than the EU AI Act
- [x] The US relies mainly on existing laws, voluntary frameworks such as the NIST AI RMF, and state and local laws, while the EU uses a binding risk-based regulation
- [ ] Neither the US nor the EU regulates AI in any way
- [ ] The EU relies only on voluntary frameworks

### essay 15
**Short essay (15 points).** An auto insurer plans to price policies using data from a smartphone app that tracks driving (speed, braking, time of day, and location). In 300 to 450 words: (a) identify two ethical issues, using at least one ethical lens and one concept from Modules 5 or 6 (for example, proxy discrimination, accuracy, or manipulation); (b) identify the applicable US legal frameworks and explain how the GDPR would add requirements if the insurer operated in the EU; and (c) recommend two privacy or data management techniques and explain what each protects and what it costs.

### essay 15
**Short essay (15 points).** You are the data analyst at a regional hospital that stores patient records and is considering an AI tool to predict which patients will miss appointments. Using the course synthesis checklist, write 300 to 450 words that: (a) identify the three highest risks, with likelihood and impact scores and the NIST CSF or AI RMF function that addresses each; (b) explain who should be accountable for the tool's outcomes and what affected patients should be told; and (c) state whether the hospital should proceed, proceed with changes, or not proceed, and why.
