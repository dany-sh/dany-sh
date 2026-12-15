[← All AI case studies](../README.md#ai-case-studies)

# A real citation can still support the wrong claim

**Research assistant** · OpenAI API · SQLite · Source review

Suppose a company brief says a studio opened two locations in June. Its citation leads to a genuine announcement about the first opening. The link works, the month matches, and the number is still unsupported.

![A fictional studio brief claims two openings. A reviewer compares the announcement and narrows the claim to one opening.](research.gif)

*Illustrated review using a fictional studio and an invented announcement. The correction represents a human review decision.* [View the still illustration](research.png)

## What I built

I built a research assistant that generates company briefs with citations. It checks source links and response identifiers, then stores the supporting records in SQLite so I can return to the evidence behind a brief.

## Where human judgment matters

I separate two questions during review.

1. **Can I trace the statement?** I need to find the response and the source it referenced.
2. **Does the evidence support every material detail?** Here the announcement supports the timing of the first opening. It says nothing about a second location.

I would keep the narrower statement and look for a separate announcement before adding the second location. Saving the supporting record makes that review possible without asking the model to recreate its earlier research.

[Back to the conversational assistant →](conversation.md)
