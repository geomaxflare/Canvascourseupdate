# Part 3 - Sharing and Licensing Data with Partners

### Purpose

When an organization shares data with a vendor or partner, it does not hand off its responsibility. Many of the largest data breaches and scandals began with a partner. This page covers the legal roles, contracts, and checks that govern data sharing, which is Course Outcome 3.

**After this page, you will be able to:** identify the legal roles in a data-sharing relationship, list the contract terms that protect shared data, and describe the risks of licensing and acquiring data.

### Legal roles

| Framework | Organization that decides | Organization that acts on its behalf | Required agreement |
| --- | --- | --- | --- |
| **GDPR** | Controller | Processor | Data processing agreement meeting Article 28 |
| **HIPAA** | Covered entity | Business associate | Business associate agreement (BAA) |
| **GLBA** | Financial institution | Service provider | Contract requiring safeguards (Safeguards Rule) |
| **US state privacy laws** (for example, California) | Business / controller | Service provider / processor | Contract limiting use of the data |

The common rule: **the partner may use the data only for the purposes the original organization allows, and must protect it.**

### What a data-sharing contract should cover

- The specific purposes for which the partner may use the data, and a ban on other uses (including selling it or training its own models on it).
- Security requirements and the right to audit them.
- Breach notification deadlines.
- Limits on subcontractors (sub-processors).
- Return or deletion of data when the contract ends.
- Compliance with applicable laws (HIPAA, GDPR, state laws) and cooperation with individuals' rights requests.
- Liability and indemnification if the partner causes a breach.

### When partners cause harm

- **Target (2013):** attackers entered Target's network using credentials stolen from a heating and air-conditioning vendor, then stole payment card data for about 40 million cards. Vendor access was the entry point.
- **Facebook and Cambridge Analytica (2014 to 2018):** an app developer collected data from users who took a quiz and from their friends, then passed it to a political consulting firm in violation of Facebook's policies. This is Case Analysis 4.

### Licensing big data

Organizations also **acquire** data by licensing it from brokers, scraping websites, or buying data sets. Questions to ask before using acquired data:

| Question | Why it matters |
| --- | --- |
| How was the data originally collected, and did those people agree to this use? | A license from a broker does not fix data that was collected improperly |
| What does the license allow? | Licenses often limit purpose, sharing, and how long data may be kept |
| Does the website's terms of use allow scraping? | In *hiQ Labs v. LinkedIn*, courts found that scraping public profiles likely did not violate the federal anti-hacking law, but hiQ was later found to have breached LinkedIn's user agreement. Contract and copyright claims remain. |
| Is the data sensitive or about children? | Special laws may apply regardless of the license |

### Ethical dimension

Martin's shared-responsibility view applies directly: each organization in the data supply chain is responsible for the uses it enables. "Our partner did it" did not protect Facebook's reputation or its finances.

### Check your understanding

1. A hospital sends patient data to a cloud analytics vendor. What agreement does HIPAA require, and what must it say?
2. Name three contract terms that would have limited the harm in the Cambridge Analytica case.
3. Why does licensing data from a broker not end your ethical responsibility for how it was collected?
