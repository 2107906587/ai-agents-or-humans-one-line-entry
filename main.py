"""Who gets paid when the machines do the work?

This little script carries a single sentence that answers that question
with a bet on where the money actually ends up.

The year in the sentence is 2027, close enough to feel concrete and far
enough away that the prediction can still breathe. By then, the thinking
goes, software agents will be doing a large share of the day-to-day
labour: drafting, scheduling, researching, summarising, coding the
routine parts, answering the routine questions. That part of the
prediction is the easy part. The interesting part is what does not
change.

The sentence draws a line between doing the work and getting paid for
it. Those are two different jobs, and only one of them is being
automated. Somebody still has to be the person a client calls when
things go wrong. Somebody still has to be trusted with the decision,
with the budget, with the reputation. Somebody still has to send the
invoice, and somebody still has to be the name on it. The claim here is
that the somebody stays human, even when the doing is handed over.

That is why the sentence is built as a contrast. The first half gives
the machines their due: they do the work, and nobody is pretending
otherwise. The second half keeps three things firmly in human hands,
listed one after another so the weight of them accumulates: the
clients, the trust, and the invoice. Each of those is a different kind
of ownership. Clients are relationships. Trust is a reputation that has
to be earned over time and can be lost in an afternoon. The invoice is
the moment the value turns into money. Owning all three is what earning
means, and the sentence says that ownership is not for sale to the
agents.

A single sentence was the right shape for this. The format asks for one
line, and a one-line prediction should land like a headline, not like
an essay. There is no room for hedging, so the sentence does not hedge:
it states the outcome plainly and lets the reader argue with it. The
dash in the middle does the work of a paragraph break, pivoting from
concession to conclusion in a single beat.

Running this script produces that sentence as a file, exactly as
written, so it can be handed to whatever reads the entry next.
"""

# The entry line itself: one sentence, kept as a single string so that
# what gets written to disk is byte-for-byte what was composed here.
# The em dash is part of the sentence's rhythm, not decoration; it marks
# the turn from what the agents do to what the humans keep.
ENTRY = "Humans still earn more by 2027 — agents do the work, but humans own the clients, the trust, and the invoice."

# The destination is fixed by the harness that grades the entry: a file
# called entry.txt inside an output directory at the filesystem root.
# pathlib keeps the path handling tidy and portable instead of string
# concatenation, which is how small path bugs usually sneak in.
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")


def main():
    """Write the entry line to the output file and echo it to stdout."""
    if not ENTRY or len(ENTRY) > 280:
        raise SystemExit("ENTRY must be 1-280 characters.")
    # Make sure the output directory exists before writing. If the
    # harness has already created it, this is a harmless no-op; if it
    # has not, the write would fail without this step. Parents are
    # created too, so a missing intermediate directory is not a problem.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Write the sentence as UTF-8. The encoding matters here because
    # the line contains an em dash, which is not an ASCII character; an
    # implicit platform default could mangle it on some systems.
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    # Print the same line to standard output so a human watching the run
    # can see exactly what was stored, with nothing added or trimmed.
    print(ENTRY)


# Only run when executed directly as a script, so importing this module
# from somewhere else does not trigger a write as a side effect.
if __name__ == "__main__":
    main()
