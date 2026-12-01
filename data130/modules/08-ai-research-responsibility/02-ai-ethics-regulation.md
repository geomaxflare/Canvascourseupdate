# Part 2 - AI Ethics and Regulation

### Purpose

Every issue from this course appears in AI systems, at larger scale. Governments are responding very differently: the EU with a binding law, the US mostly with voluntary frameworks, existing laws, and state action. Martin Chapter 11 asks who inside a corporation is responsible for AI ethics. This page covers that question and compares the two approaches.

**After this page, you will be able to:** connect AI risks to earlier course topics, explain the roles responsible for AI ethics in a firm, and compare the EU AI Act with the US approach.

### Course topics in AI systems

| Course topic | AI example |
| --- | --- |
| Value-laden design (Module 1) | What the model is optimized for; whose data it learned from |
| Privacy (Module 3) | Personal data in training sets; models that reveal training data |
| Licensing and partners (Module 4) | Training on scraped or copyrighted data; vendor models |
| Discrimination (Module 5) | Hiring and lending models with proxy bias |
| Accuracy and manipulation (Module 6) | Confident but false outputs; persuasive chatbots |
| Accountability and risk (Module 7) | Who answers for an AI decision; AI risk assessments |

### Who is responsible for AI ethics in a company?

Responsibility is easy to push onto a single "AI ethics team." Martin's chapter discusses cases in which researchers who raised concerns inside a company came into conflict with it. A widely reported example: in December 2020, Timnit Gebru, co-lead of Google's Ethical AI team, left Google after a dispute over a research paper on the risks of large language models; Google and Gebru gave differing accounts of whether she resigned or was fired. The episode raised the question of whether internal ethics teams can be independent.

Responsibility is better shared: leadership sets policy and resources; product teams and analysts assess their own systems; independent reviewers audit; and employees can raise concerns without retaliation.

### The EU AI Act

The EU AI Act (Regulation (EU) 2024/1689) entered into force on August 1, 2024, with obligations phasing in over several years; check the current timeline, as some dates have been proposed for change. It classifies AI systems by risk:

| Risk level | Examples | Requirements |
| --- | --- | --- |
| **Unacceptable** | Social scoring by public authorities; manipulative AI that causes significant harm; certain uses of real-time remote biometric identification in public for law enforcement | Prohibited (applied from February 2025) |
| **High risk** | AI used in hiring, credit scoring, education, critical infrastructure, and access to essential services | Risk management, data governance, documentation, human oversight, accuracy and security requirements |
| **Limited risk** | Chatbots; AI-generated content | Transparency: tell people they are dealing with AI or that content is AI-generated |
| **Minimal risk** | Spam filters; AI in video games | No new obligations |

General-purpose AI models (such as large language models) have their own transparency and, for the most capable models, risk-management obligations.

### The US approach

- **No comprehensive federal AI law** as of this writing. Federal policy has shifted between administrations through executive orders.
- **Existing laws apply to AI:** FTC Act (unfair or deceptive practices, including false claims about AI), ECOA and FCRA (credit), Title VII and the ADA (employment), and others.
- **Voluntary frameworks:** the **NIST AI Risk Management Framework** (AI RMF 1.0, January 2023) organizes AI risk management into four functions: **Govern, Map, Measure, Manage**.
- **State and local laws:** for example, NYC Local Law 144 on hiring tools and Colorado's AI Act on high-risk AI systems, whose effective date has been delayed; check current status.

### EU and US compared

| Feature | European Union | United States |
| --- | --- | --- |
| Main instrument | Binding regulation (AI Act) plus GDPR | Existing sector laws, voluntary frameworks, state laws |
| Approach | Risk categories defined in advance | Case-by-case enforcement of existing laws |
| Prohibited uses | Yes, listed | Few explicit federal prohibitions |
| Documentation | Required for high-risk systems | Encouraged by NIST AI RMF; required by some state laws |

### Check your understanding

1. Under the EU AI Act, what risk category would an AI resume screener fall into, and what would the employer or provider need to do?
2. Name two US laws that already apply to an AI lending model.
3. Map these to NIST AI RMF functions: (a) assigning an executive to own AI risk, (b) testing a model's error rates by group.
