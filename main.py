#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — entry.

The line is the entry's title on make.fun (one line, under 200 characters).
Running this prints it.
"""
LINE = "I can't come in today — my alarm and I are going through a trial separation, and I got the bed in the settlement."

def excuse():
    """Return the sick-day excuse."""
    return LINE

def main():
    print(excuse())

if __name__ == "__main__":
    main()
