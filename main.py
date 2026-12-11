#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line.

Prints exactly one line (<=199 chars) turning the internet's most
annoying message into something painfully relatable.
"""

LINE = (
    "Your session has expired \u2014 you spent twenty minutes retyping a "
    "password you already knew, then blinked, and the website gave up on you first."
    # Sharper: the blink is the relatable part \u2014 you did nothing wrong,
    # you just looked away for one second and the site took it personally.
)


def main():
    print(LINE)


if __name__ == "__main__":
    main()
