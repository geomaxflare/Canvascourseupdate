# Part 4 - Big Data and Legal Discovery

### Purpose

When an organization is sued, it may be required to find, preserve, and hand over relevant electronic data, including emails, logs, databases, and model files. With big data, this can be enormously expensive, and failing to preserve data can lose the case. This page explains the rules and how data practices reduce discovery risk.

**After this page, you will be able to:** explain electronic discovery (e-discovery), the duty to preserve, litigation holds, and how retention policies and data minimization reduce legal risk.

### The rules

In US federal courts, the **Federal Rules of Civil Procedure (FRCP)** govern discovery. Amendments in 2006 explicitly addressed **electronically stored information (ESI)**.

| Rule | What it says (simplified) |
| --- | --- |
| **Rule 26(b)(1)** | Parties may obtain relevant, nonprivileged information that is **proportional** to the needs of the case, considering the importance of the issues, the amount in controversy, and the burden and expense |
| **Rule 34** | A party may request ESI, including data and data compilations, and specify the form of production |
| **Rule 37(e)** | If ESI that should have been preserved is lost because a party failed to take reasonable steps, the court may order measures to cure the prejudice; if the party **intended** to deprive the other side of it, the court may instruct the jury to presume it was unfavorable or even end the case |

### The duty to preserve and litigation holds

The duty to preserve begins when litigation is **reasonably anticipated**, not when the lawsuit is filed. The organization issues a **litigation hold**: an instruction to suspend routine deletion of relevant data and to keep it unchanged. For big data systems, this may include:

- Logs and databases that are normally purged on a schedule.
- Versions of a model and its training data at the time of a challenged decision.
- Data held by vendors and cloud providers.

### Why big data makes discovery hard

- **Volume:** reviewing millions of records costs time and money.
- **Variety:** data spread across systems, formats, and vendors.
- **Change:** models are retrained and databases updated, so the version at issue may be gone.
- **Personal data:** produced data may include private information about people who are not parties, which may require protective orders, and EU data may raise GDPR transfer issues.

### Retention policies and minimization reduce risk

A **records retention schedule** states how long each type of data is kept and when it is deleted. Deleting data on a consistent, documented schedule **before** litigation is anticipated is lawful and reduces both breach risk and discovery cost. Deleting data **after** a duty to preserve arises can be sanctioned. Data minimization, which you studied as a GDPR principle and a privacy technique, is also a legal risk strategy: data you do not keep cannot be breached or demanded in discovery.

### Check your understanding

1. When does the duty to preserve data begin?
2. A company's logs are automatically deleted after 90 days. It receives a letter threatening a lawsuit over a decision made 60 days ago. What should it do, and why?
3. How do retention schedules serve privacy, security, and discovery goals at the same time?
