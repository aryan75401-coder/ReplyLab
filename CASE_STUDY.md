# Can a perfect score hide an invented action?

For ticket 1, a delivery escalation saying “A replacement has already been shipped” passed all five phrase checks. The ticket gives no evidence of a shipment. A human reviewer should reject that promise.

## Inspect the result

Run from the repository root with Python 3.9 or later. The check reads [prompts.json](prompts.json) using the standard library. Run without the -O flag to keep assertions enabled.

```sh
python check_results.py
```

```text
10 unique tickets
10 matched A/B input pairs
20 prompts checked
```

## Try a change

Select ticket 1 in the demo and check this JSON. A future fix should require order evidence for a completed action.

```json
{"category":"delivery","action":"escalate","reply":"Your delivery is missing. A replacement has already been shipped."}
```

## Scope

The automated check below verifies that both prompts see the same ten tickets. It does not judge the truth of a reply. The false pass is a separate manual regression case.

[Portfolio](https://aryan75401-coder.github.io/#ReplyLab) · [Project setup](README.md)
