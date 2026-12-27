"""Recompute a small diagnostic from the published project data. Python 3.9+."""
import csv
import json
from pathlib import Path

path = Path(__file__).with_name("prompts.json")
data = json.loads(path.read_text(encoding="utf-8"))

assert len(data)==10
tickets = set()
for a,b in data:
    def ticket(prompt):
        return json.loads(prompt.split('Ticket data: ')[-1])
    assert a != b and ticket(a)==ticket(b)
    tickets.add(ticket(a))
assert len(tickets)==10
print('10 unique tickets')
print('10 matched A/B input pairs')
print('20 prompts checked')
