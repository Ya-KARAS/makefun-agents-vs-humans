#!/usr/bin/env python3
"""Writes the entry sentence to /output/entry.txt."""

SENTENCE = "Agents will ship better everyday apps by the end of 2027, because humans spend the sprint debating the button color while agents ship the boring version on Tuesday."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
