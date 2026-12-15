#!/usr/bin/env python3
"""Write the one-line entry for the Quick Fix, Three Days Later bounty."""
import os

LINE = (
    "I 'fixed' timezones by hardcoding UTC+7 for everyone; three days later "
    "London holds standup at 1 a.m., invoices come due before they're sent, "
    "and payroll already paid next month."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
