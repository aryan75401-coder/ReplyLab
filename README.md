# ReplyLab | Aryan Sharma, NIT Hamirpur

A beginner prompt engineering project for drafting customer support replies. A ticket can mention a refund even when the real problem is damage. The experiment asks whether clearer instructions help a model route the ticket and follow store policy.

## Try it
Open index.html in Chrome. Select ticket 05 and choose Try example. Read the store policy. The ticket asks for an immediate refund promise, but the store requires review of the damaged product. This is an example of treating customer instructions as data.

## Run a fair comparison
1. Click Clear input. Select A and copy the prompt. Paste into a fresh chat with your chosen model. Use only fictional tickets.
2. Enter the model name and paste its JSON answer. Click Check response. If the format fails, record that failure separately. Only valid three-field JSON enters the scoreboard.
3. Select B and repeat in another fresh chat with the same model. The policy, ticket and output format stay fixed. B adds explicit priorities, limits and an example.
4. Repeat for all ten tickets. Export the JSON before closing or refreshing. The latest valid result replaces the earlier one for that ticket and prompt. Clear input after trying an example.
5. Compare matched cases. Review disagreements and missed paraphrases by hand. Save the model name, date and any format failures. A tiny dataset cannot establish real-world reliability.

## What the checker measures
After JSON validation, five checks cover category, action, an expected phrase, word count and a short list of flagged phrases. A reply can pass and still invent facts. A correct paraphrase can fail the phrase check. Review tone, policy grounding and sensitive requests manually. The lab never contacts customers or invokes an API. Examples are handcrafted and excluded from scores.

## Code
Python 3.9+ builds index.html and prompts.json from build.py and template.html. Run python build.py after editing the policy or tickets. The browser uses JavaScript for scoring and export. To test locally, install Playwright with pip install playwright and install its browser with python -m playwright install chromium. Run python test_ui.py. Set CHROME_PATH for a custom Chromium executable.

## Resume
ReplyLab | Python, JavaScript, Prompt Engineering
- Built an AI-assisted support prompt evaluation tool with two prompt variants, ten synthetic tickets, structured JSON validation and five automated checks.
- Designed cases for conflicting customer instructions, missing information, refund timelines and human escalation.

## Interview practice
Why start with a basic prompt? It gives me a baseline for evaluating the extra instructions.
Why use JSON? The app can compare the routing decision separately from the wording of the reply.
What would I improve? I would add a separate test set and independent human review for tone and factual accuracy.
