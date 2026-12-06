"""Entry for the make.fun bounty
"AI Agents or Humans: One Line — Who Earns More by 2027?"

Writes the entry line to /output/entry.txt (UTF-8).
"""

from pathlib import Path

ENTRY = "Humans still earn more by 2027 — agents do the work, but humans own the clients, the trust, and the invoice."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
