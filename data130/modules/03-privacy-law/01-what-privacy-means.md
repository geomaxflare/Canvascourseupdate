# Part 1 - What Privacy Means

### Purpose

You cannot protect privacy if you cannot say what it is. Common definitions ("keeping secrets," "control over my data") fail in big data settings, where data about you is created by others and combined in ways you never see. This page gives you a definition that works for analysis.

**After this page, you will be able to:** compare three definitions of privacy, explain why notice and consent fall short, and describe privacy as a responsibility shared by everyone who handles data.

### Three ways to define privacy

| Definition | Idea | Weakness in big data settings |
| --- | --- | --- |
| **Secrecy (public versus private)** | Information is private if it is hidden, and fair game once disclosed | Almost everything is "disclosed" to someone, such as an app, a bank, or a store |
| **Control** | Privacy means individuals control their information | People cannot control data held by brokers they have never heard of, or inferences made about them |
| **Contextual integrity / social contract** | Information flows are appropriate when they match the norms of the context where the information was shared | Requires judgment about norms, but explains most real privacy complaints |

Martin's work, building on Helen Nissenbaum, favors the third definition. Your pharmacy knowing your prescriptions is appropriate; your pharmacy selling them to your employer is not, even though the information is the same.

### Why notice and consent fall short

The traditional US approach is **notice and choice**: tell people what you do in a privacy policy and let them decide. Problems:

- Privacy policies are long and hard to read, and few people read them.
- People cannot predict what can be **inferred** from their data, such as health conditions from purchases.
- Consent is often all-or-nothing: agree or do not use the service.
- One person's choice affects others. Sharing your contacts or DNA reveals information about people who never agreed.

### Shared responsibility

Because individuals cannot protect themselves alone, Martin argues that responsibility is shared among everyone in the data supply chain: the firm that collects data, the brokers and partners who receive it, the analysts who build models, and the regulators who set rules. For an analyst, this means asking "Would the people this data is about expect this use?" even when the law does not require it.

### Inference is a privacy issue

Big data often creates new, sensitive information that no one disclosed. Models can estimate pregnancy from shopping, sexual orientation from social connections, or health conditions from location visits. A privacy analysis should include what the data **reveals**, not only what it **contains**.

### Check your understanding

1. Explain why "they agreed to the privacy policy" does not fully answer a privacy question.
2. A health insurer buys data showing a customer often visits fast-food restaurants. Using contextual integrity, explain the privacy concern.
