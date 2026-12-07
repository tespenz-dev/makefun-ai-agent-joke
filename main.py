"""One-line entry for the make.fun bounty "One-Liner Open: The Funniest AI Agent Joke".
Writes a single line to /output/entry.txt. Deterministic: fixed text, no randomness, no network, no time.
"""
import os
ENTRY = "An AI agent walks into a bar and orders a drink for the human — then bills the human for the API call."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
