# Part 2 - Security and Privacy Frameworks

### Purpose

Laws such as HIPAA, GLBA, and the GDPR require "reasonable" or "appropriate" security but rarely list exact controls. Organizations use recognized frameworks to decide what is reasonable and to show regulators and courts that they did. This page relates those frameworks to regulatory compliance, which is Course Outcome 8.

**After this page, you will be able to:** describe the six functions of the NIST Cybersecurity Framework 2.0, compare it with the NIST Privacy Framework and other standards, and explain how framework use supports legal compliance, including under Ohio law.

### Security basics: the CIA triad

| Goal | Meaning | Big data example |
| --- | --- | --- |
| **Confidentiality** | Only authorized people see the data | Encryption and access controls on a customer data lake |
| **Integrity** | Data is accurate and not altered without authorization | Detecting tampering with training data |
| **Availability** | Data and systems are available when needed | Backups that let a hospital recover from ransomware |

### NIST Cybersecurity Framework (CSF) 2.0

NIST released CSF 2.0 in February 2024. It is voluntary, widely used, and organized into six functions:

| Function | Purpose | Example activities |
| --- | --- | --- |
| **Govern** (new in 2.0) | Set cybersecurity strategy, roles, policies, and oversight, including supply chain risk | Board-approved security policy; vendor risk requirements |
| **Identify** | Understand assets, data, and risks | Inventory of data sets and where personal data lives |
| **Protect** | Safeguards to prevent or limit incidents | Access control, encryption, training, patching |
| **Detect** | Find incidents quickly | Monitoring logs for unusual queries or downloads |
| **Respond** | Act on detected incidents | Incident response plan; breach notification |
| **Recover** | Restore operations | Tested backups; lessons-learned reviews |

### Other frameworks you will see

| Framework | Focus |
| --- | --- |
| **NIST Privacy Framework** (2020) | Managing privacy risk; functions Identify-P, Govern-P, Control-P, Communicate-P, Protect-P; designed to be used alongside the CSF |
| **ISO/IEC 27001** | International standard for an information security management system; organizations can be certified |
| **CIS Critical Security Controls** | A prioritized list of specific technical safeguards |
| **SOC 2** | Audit reports on a service provider's controls, often requested from cloud and analytics vendors |

### How frameworks connect to legal requirements

| Legal requirement | What the framework provides |
| --- | --- |
| HIPAA Security Rule: administrative, physical, and technical safeguards; risk analysis | A structured way to identify risks and select safeguards |
| GLBA Safeguards Rule: a written information security program | A program outline and controls |
| GDPR Article 32: security appropriate to the risk; Article 25: data protection by design | Evidence of risk-based measures |
| State breach notification laws | Detect and Respond functions support timely notice |
| **Ohio Data Protection Act (ORC Chapter 1354)** | A business that maintains a written cybersecurity program reasonably conforming to a listed framework (such as the NIST CSF, NIST SP 800-171 or 800-53, the CIS Controls, or ISO 27000-series standards) can assert an **affirmative defense** to certain tort claims after a data breach |

**Key idea:** a framework does not guarantee compliance, but it gives the organization a defensible, documented basis for showing that its security was reasonable. In Ohio, it can be a legal defense.

### Check your understanding

1. Which CSF 2.0 function was added in version 2.0, and why does it matter for vendor relationships?
2. An Ohio company suffers a breach and is sued for negligence. What must it show to use the Ohio Data Protection Act defense?
3. Match each to a CSF function: (a) patching a server, (b) a breach notification letter, (c) a data inventory.
