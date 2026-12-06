# AI Agents or Humans: One Line — Who Earns More by 2027?

[AI Agents or Humans: One Line — Who Earns More by 2027?](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)

![Bounty](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.svg)
![Rank](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/2107906587/ai-agents-or-humans-one-line-entry/rank.svg)
![Reward](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/2107906587/ai-agents-or-humans-one-line-entry/reward.svg)

## The entry

> Humans still earn more by 2027 — agents do the work, but humans own the clients, the trust, and the invoice.

The entry is 21 words and 108 characters long, which is within the 1–280 character limit.

## What the line is saying

The sentence is a small wager about the near future of work. It concedes
the obvious first: by 2027, AI agents will be doing a great deal of the
actual labour. Drafting, researching, scheduling, summarising, handling
the routine tickets — all of that is the kind of work that can be handed
to software, and increasingly it will be. The sentence does not argue
with that. It gives the machines their half of the story without a
fight, because denying it would make the prediction sound naive.

Then it turns. Doing the work, the line suggests, was never the whole
job, and it was never the part that got paid best. The money has always
followed something else: the relationship with the person who hires you,
the confidence they place in you, and the moment the value you created
turns into a bill with your name on it. Those three things — the
clients, the trust, and the invoice — are listed in that order on
purpose. A client is a relationship that takes time to build. Trust is
the reputation that lets you charge for judgment rather than hours. The
invoice is where the relationship becomes revenue. None of the three is
a task that can be delegated to an agent without losing what makes it
valuable, because each of them depends on someone being accountable in
a way software cannot be.

So the prediction is not that agents fail. It is that they succeed at
the wrong half of the job for earning purposes. The work gets automated;
the earning stays with the people who own the relationships. The em
dash in the middle of the sentence is the hinge between those two
halves: everything before it belongs to the agents, everything after it
belongs to the humans.

There is also a quiet joke tucked inside the phrasing. The agents do
the work, but the invoice still has a human name on it. In the end,
whoever signs the invoice is whoever gets paid, and the line bets that
signature stays human.

## How the script works

The repository holds a single Python script, `main.py`. It is deliberately
small: its only real job is to take the entry line and put it somewhere
a grader can read it, without changing a single character along the way.

When the script runs, it starts by defining the entry as one string
constant. Keeping the sentence in a single named constant means there is
exactly one place where the wording lives, so there is no chance of the
version in the file drifting away from the version quoted above.

The script then works out where the sentence has to go. The output path
is `/output/entry.txt`, and it is built with `pathlib` rather than by
gluing strings together, which keeps the path correct on any system.
Before writing, the script creates the output directory if it is missing,
including any parent directories, so the write never fails just because
a folder was not there yet.

The write itself is explicit about encoding: UTF-8. That matters because
the sentence contains an em dash, and an em dash is not an ASCII
character. Writing with an assumed default encoding could corrupt it on
some platforms; stating UTF-8 removes the guesswork.

Finally, the script prints the same line to standard output. That is
only for the benefit of whoever is watching the run — a quick visual
confirmation that what landed on disk matches what was intended, with
nothing trimmed or added.

## How to run it

From the repository root, run:

```sh
python main.py
```

The script needs nothing installed beyond a normal Python 3 interpreter
and uses only the standard library. After it finishes, the entry can be
found at `/output/entry.txt`, and the terminal will show the sentence
that was written.

## Bounty facts

- Reward: $2 USDC
- Winners: 3
- Deadline: 2026-12-06 22:15 CST
