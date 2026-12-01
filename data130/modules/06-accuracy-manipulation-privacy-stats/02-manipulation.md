# Part 2 - Gamification and Manipulation

### Purpose

Big data lets companies test thousands of design variations and learn exactly which ones change behavior. That power can help people (reminders to take medication) or exploit them (designs that make it hard to cancel). Martin Chapter 9 draws the line between legitimate influence and manipulation; this page gives you tests and legal examples.

**After this page, you will be able to:** distinguish persuasion, nudging, and manipulation, identify common dark patterns, and recognize when they violate the law.

### Persuasion, nudges, and manipulation

| Type | How it works | Respects the person's choice? |
| --- | --- | --- |
| **Persuasion** | Gives reasons and information | Yes |
| **Nudge** | Arranges choices to make one easier (a default), while leaving others open | Often, if transparent and in the person's interest |
| **Manipulation** | Exploits a weakness or bias to steer a choice the person would not make if they understood what was happening | No |

A useful test: **Would the design still work if the person fully understood it?** A reminder still works; a hidden fee does not.

### Gamification

Gamification applies game elements (points, streaks, badges, leaderboards) outside games. It can motivate learning or exercise. It becomes a concern when it serves the company's goals at the user's expense, for example streaks that pressure workers to skip breaks, or rewards that keep children spending.

### Common dark patterns (FTC, 2022)

The FTC staff report *Bringing Dark Patterns to Light* (September 2022) describes common tactics, including:

| Dark pattern | Example |
| --- | --- |
| **Hard to cancel ("roach motel")** | One click to sign up; a phone call during business hours to cancel |
| **Hidden costs / drip pricing** | Fees revealed only at the last step of checkout |
| **Disguised ads** | Ads made to look like content or search results |
| **Confirmshaming** | "No thanks, I don't like saving money" |
| **Privacy-intrusive defaults** | Data sharing turned on by default, buried in settings |
| **False urgency or scarcity** | "Only 2 left! Offer ends in 5:00" when untrue |

### Legal enforcement example: Epic Games

In December 2022, the FTC announced that Epic Games, maker of *Fortnite*, would pay a total of $520 million: a $275 million penalty for violating the Children's Online Privacy Protection Act (COPPA) and $245 million in refunds to consumers for using dark patterns that led players to make unwanted purchases. The FTC relied on Section 5 of the FTC Act (unfair or deceptive practices) for the dark patterns.

Source: [FTC press release, December 19, 2022](https://www.ftc.gov/news-events/news/press-releases/2022/12/fortnite-video-game-maker-epic-games-pay-more-half-billion-dollars-over-ftc-allegations).

The GDPR also addresses manipulative consent designs: consent must be freely given and as easy to withdraw as to give, so pre-checked boxes and hidden "reject" buttons do not produce valid consent.

### The analyst's role

A/B tests are routine in analytics. Before running one, ask: What behavior are we optimizing? Does the winning design help users or only the metric? Would we be comfortable showing users the test?

### Check your understanding

1. Apply the "would it still work if understood" test to (a) a default of enrolling employees in a retirement plan and (b) a countdown timer that resets every visit.
2. Which law did the FTC use against Epic's dark patterns, and which law against its handling of children's data?
