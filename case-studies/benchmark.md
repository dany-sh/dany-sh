[← All AI case studies](../README.md#ai-case-studies)

# Choosing a model for a live conversation

**Model evaluation** · TypeScript · Latency analysis · Human review

I wanted to know how long someone waits for a useful answer. A model can win on median completion time and still leave a speaker waiting through an awkward pause on harder questions.

![Three synthetic model profiles appear in the comparison table, followed by human quality scores.](benchmark.gif)

*Actual comparison panel with invented profiles, timings and scores. These numbers demonstrate how to read the table and make no claim about any provider.* [View the still screenshot](benchmark.png)

## How I compare runs

I hold the questions, instructions and response format constant, then repeat the questions across model settings. I measure the model separately from speech recognition and retrieval so I can tell which part of the application deserves attention.

- **First message** tells me when output first becomes visible. It can arrive later than the first token.
- **Median and 95th percentile** show a typical wait and a longer wait that users will still encounter regularly.
- **Error rate** includes failed attempts. Otherwise, a model that drops difficult questions could look unusually fast.
- **Human review** adds correctness, usefulness and concision to the comparison.

## Reading the example

Demo B has the fastest median at 980 ms. Its 95th percentile is 3,100 ms. Demo C takes longer on a typical question, but its 95th percentile is 2,250 ms and it scores better in the sample review.

I’d take both into a conversation replay and check whether the first visible sentence actually helps the speaker. A quick opening that says nothing useful still costs time.

[Next case study · Reviewing proposed actions →](agent.md)
