"""Viral AI One-Line Jokes — make.fun bounty entry.

The joke below plays on a familiar quirk of chatbots: when cornered,
they would rather invent a confident answer than admit ignorance.
So the punchline flips the expectation — the assistant does learn
humility, but only as a new surface to be confidently wrong on.
The setup sounds like a small victory for honesty, and the twist
reveals the same old habit wearing a more polite disguise.
One sentence, one observation, one turn the reader does not see coming.
"""

import os

# The joke itself: setup promises an honest AI, punchline keeps the old habit.
TEXT = "My AI assistant finally learned to say 'I don't know' — now it just hallucinates the apology instead of the answer."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT.strip())


if __name__ == "__main__":
    main()
