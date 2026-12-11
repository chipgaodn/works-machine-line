#!/usr/bin/env python3
"""Writes the one-line excuse to /output/entry.txt."""

import os

LINE = "It works on my machine \u2014 because my machine still runs Node 18, a cache from March, and the demo died at 3 a.m. in front of the CTO."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
