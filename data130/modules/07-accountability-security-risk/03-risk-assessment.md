# Part 3 - Risk Assessment

### Purpose

Every organization has limited time and money for protection. A risk assessment decides where to spend it by identifying what could go wrong, how likely it is, and how bad it would be. Course Outcome 6 asks you to examine the elements of a risk assessment and use them to construct solutions. This page teaches a simple method based on NIST SP 800-30 that you will use in Case Analysis 7.

**After this page, you will be able to:** identify the elements of a risk assessment, score risks by likelihood and impact, choose a risk response, and recognize when a GDPR data protection impact assessment is required.

### Elements of a risk assessment

| Element | Definition | Example |
| --- | --- | --- |
| **Asset** | What is valuable and needs protection | A database of 2 million customer records |
| **Threat** | A source of potential harm | External attacker; careless employee; vendor |
| **Vulnerability** | A weakness a threat can exploit | Unpatched web software; weak passwords; excess access |
| **Likelihood** | How probable it is that the threat exploits the vulnerability | Low, moderate, high |
| **Impact** | How severe the harm would be, to the organization **and** to the people in the data | Low, moderate, high |
| **Risk** | The combination of likelihood and impact | Risk score = likelihood × impact |
| **Controls** | Measures that reduce likelihood or impact | Patching, encryption, multi-factor authentication, minimization |

### The process (based on NIST SP 800-30)

1. **Prepare:** define the scope (which system, which data) and the scoring scale.
2. **Conduct:** list threats and vulnerabilities, rate likelihood and impact, and calculate risk.
3. **Communicate:** report results to the people who decide.
4. **Maintain:** repeat when systems, threats, or laws change.

### Risk responses

| Response | Meaning | Example |
| --- | --- | --- |
| **Mitigate** | Add controls to lower likelihood or impact | Encrypt the database |
| **Avoid** | Stop the risky activity | Do not collect Social Security numbers at all |
| **Transfer** | Shift the financial impact to another party | Cyber insurance; contract indemnification |
| **Accept** | Knowingly live with a low risk | Accept a low-impact risk on a public data set |

### Worked example: a risk register

Scale: 1 = low, 2 = moderate, 3 = high. Risk = likelihood × impact (1 to 9).

| Risk | Likelihood | Impact | Score | Response and control | CSF function |
| --- | --- | --- | --- | --- | --- |
| Attacker exploits an unpatched web server holding customer data | 3 | 3 | **9** | Mitigate: patch within 7 days of critical updates; vulnerability scanning | Protect, Identify |
| Analyst emails an unencrypted spreadsheet of customer records | 2 | 3 | **6** | Mitigate: data loss prevention tool; training; minimization | Protect |
| Vendor with database access is breached | 2 | 3 | **6** | Mitigate and transfer: contract security terms, audits, insurance | Govern |
| Model trained on customer data reveals sensitive inferences | 2 | 2 | **4** | Mitigate: privacy review before deployment | Govern, Identify |
| Public dashboard shows small cells that identify individuals | 1 | 2 | **2** | Mitigate: suppress cells under 10 | Protect |

Address the highest scores first. Note that impact includes harm to **people in the data**, not only cost to the company; that is where ethics enters the risk assessment.

### Data protection impact assessment (GDPR Article 35)

The GDPR requires a DPIA before processing that is likely to result in a **high risk** to people's rights and freedoms, such as large-scale processing of special category data, systematic monitoring of public areas, or automated decisions with significant effects. A DPIA describes the processing, assesses necessity and proportionality, identifies risks to individuals, and lists measures to address them.

### Check your understanding

1. In the risk register, why does the vendor risk map to the Govern function?
2. Give an example of "avoid" as a risk response for a big data project.
3. What is the difference between a general security risk assessment and a DPIA?
