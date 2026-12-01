# Case Analysis 6 - Releasing New York City Taxi Trip Data

### Purpose

You may have analyzed New York City taxi data in an earlier course. This case shows how a well-intended public data release exposed drivers and passengers, and asks you to redesign the release using the techniques in Part 3. It supports Course Outcome 5 (statistical and data management techniques to minimize privacy issues).

**Skills you will practice:** evaluating a de-identification method, identifying re-identification risks, and recommending a release design that balances usefulness and privacy.

### The case

In 2014, in response to a public records request, the New York City Taxi and Limousine Commission released records of every yellow taxi trip in 2013, including pickup and drop-off times and locations, fares, and tips. Instead of plain medallion and driver license numbers, the file contained values transformed with the MD5 hash function. Because medallion and license numbers follow known, short formats, a software engineer, Vijay Pandurangan, showed that all of them could be recovered by hashing every possible number and matching the results, which takes little computing time. Others then showed that by matching trips with publicly available photos of celebrities entering taxis, they could find those passengers' exact destinations and tips, and that trips from specific addresses at night could reveal where individuals lived and whom they visited. The data was also widely used for valuable research on traffic, pricing, and city planning.

Sources: Vijay Pandurangan, "On Taxis and Rainbows: Lessons from NYC's improperly anonymized taxi logs," June 21, 2014; Anthony Tockar, "Riding with the Stars: Passenger Privacy in the NYC Taxicab Dataset," Neustar Research, September 2014. (Both are widely cited; locate them through a web search.)

### Task

Write a case analysis of 1,000 to 1,300 words using the six steps:

1. **Facts** and 2. **Issue**.
3. **Stakeholders:** at least five, including drivers, passengers, researchers, and the public.
4. **Ethical analysis:** apply one Module 2 lens and Martin Chapter 8 to weigh the benefits of open data against the harms.
5. **Technical and legal analysis:**
   - Explain why hashing did not protect the identifiers (pseudonymization versus anonymization).
   - Identify at least three quasi-identifiers or linkable fields in the data.
   - Note any laws or policies relevant to a city government releasing records (public records law; whether HIPAA or the GDPR would apply, and why or why not).
6. **Recommendation:** design a better release. For **at least four** techniques from Part 3 (for example, random tokens instead of hashes, generalizing times and locations, suppressing rare trips, aggregation, differential privacy), explain how you would apply it to this data and what research use would be lost.

**What to submit:** one Word or PDF document with headings and citations.

### Criteria for Success (20 points)

| Criterion | Full credit (4) | Partial credit (2) | No credit (0) |
| --- | --- | --- | --- |
| **Facts, issue, and stakeholders** | Accurate; five or more stakeholders | Errors or fewer stakeholders | Missing |
| **Ethical analysis** | Lens and Martin Chapter 8 applied; benefits and harms both weighed | One-sided or general | Missing |
| **Technical analysis** | Correctly explains hash reversal and identifies three or more quasi-identifiers | Partly correct | Missing |
| **Legal and policy analysis** | Relevant laws or policies identified with reasons | Partly addressed | Missing |
| **Recommendation and writing** | Four or more techniques applied specifically, each with its trade-off; organized; cited; 1,000 to 1,300 words | Fewer techniques or no trade-offs | Missing |
