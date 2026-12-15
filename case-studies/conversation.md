[← All AI case studies](../README.md#ai-case-studies)

# Keeping a live answer attached to the right question

**Real-time conversational AI** · TypeScript · Electron · Retrieval · Replay testing

A conversation moves faster than a model sometimes can. Someone asks about duplicate orders, then narrows the problem to two workers processing the same event. The first answer might be correct and still be the wrong thing to show now.

![A first question about duplicate orders leads to a follow-up about concurrent workers. A short answer expands to explain the transaction.](conversation.gif)

*Actual conversation interface with scripted input and answers. The microphone was off. The timing is illustrative.* [View the still screenshot](conversation.png)

## The decision I made

I separated finding useful material from deciding whether an answer still belongs on screen. Keyword and embedding search retrieve relevant passages from local documents. As an answer arrives, the assistant checks whether the question and conversation are still current.

That distinction matters when someone corrects a detail mid-answer. A partial answer can be useful immediately, but the correction needs to take precedence even if the older request finishes successfully.

## How I test it

| Replay condition | What I look for |
| --- | --- |
| A speaker asks two questions in quick succession | Each answer stays with its own question in the feed. |
| A correction arrives during a partial answer | The corrected context drives the retry. The old completion cannot take its place. |
| The user resets while a request is pending | The next conversation starts cleanly. |
| Local material cannot support an answer | The interface makes the gap visible. |

The animation shows the ordinary follow-up path. I use controlled delays in replay tests to exercise the harder cases. That lets me reproduce a timing problem without needing the same two people to repeat a conversation.

[Next case study · Comparing model response times →](benchmark.md)
