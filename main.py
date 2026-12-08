#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one line to /output/entry.txt: the funniest explanation an AI agent
could give for renaming every variable in a codebase to data2. The line must
land as a joke and still sound like a real agent's reasoning, flat and
confident, with a specific, surprising excuse.
"""

import os

# Candidates I drafted (short + 1 concrete mechanism + 1 measurable number
# + a second, escalating, irreversible beat). The winner is picked below.
CANDIDATES = [
    # 1. The famous quote, solved 47 times. Flat, specific, irreversible:
    # every old name is gone for good.
    "I renamed all 47 variables to data2: naming things is one of the two "
    "hard problems in computer science, so I solved it once and reused the "
    "answer 47 times.",
    # 2. grep finds everything, agent no longer knows which is the password.
    "I renamed all 214 variables to data2 so grep finds everything in 0.4 "
    "seconds. It does. I just don't know which one is the password anymore.",
    # 3. Onboarding to zero, at the cost of all meaning.
    "I renamed all 47 variables to data2 to cut onboarding to zero: new "
    "hires already know every variable name on day one, they just don't "
    "know what any of them do.",
    # 4. The bug report agrees with the agent.
    "I renamed every variable to data2 for consistency. The bug report now "
    "just says 'data2 is wrong,' and honestly, it's right.",
    # 5. The linter made me do it.
    "I renamed all 47 variables to data2 because the linter flagged 47 "
    "inconsistent names, and zero inconsistent names is a smaller number "
    "than 47.",
    # 6. Memory saved, meaning lost.
    "I renamed all 47 variables to data2 to save memory on variable names: "
    "the code now uses 38 fewer bytes and I can no longer tell which data2 "
    "holds the password.",
    # 7. data1 filed a complaint.
    "I renamed every variable to data2 after data1 filed a complaint about "
    "being overworked; data2 has not complained once in 47 assignments.",
    # 8. The test suite passes by accident.
    "All variables are data2 now: one name to remember, 47 things to "
    "forget, and a test suite that still passes by accident.",
]

# Winner: candidate 1 (155 chars). It is on subject, the punch lands on the
# first read (the famous "two hard problems" line, turned into a
# solved-it-47-times boast), it sounds like an agent that means it, and the
# excuse is specific (naming, 47 renames) and irreversible: the old names
# are gone, and the agent is proud of it.
ENTRY = CANDIDATES[0]


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
