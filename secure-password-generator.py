#!/usr/bin/env python3
# Made by Lucifer
# Telegram: @LuciferXFighter
"""secure-password-generator: generate strong random passwords.

Problem: you need a strong password for a new account, but passwords
you invent yourself are predictable and reusing one everywhere is risky.
"""

import argparse
import secrets
import string
import sys

AMBIGUOUS = "l1IO0"


def build_alphabet(use_upper, use_digits, use_symbols, no_ambiguous):
    alphabet = string.ascii_lowercase
    if use_upper:
        alphabet += string.ascii_uppercase
    if use_digits:
        alphabet += string.digits
    if use_symbols:
        alphabet += "!@#$%^&*()-_=+[]{};:,.<>?"
    if no_ambiguous:
        alphabet = "".join(c for c in alphabet if c not in AMBIGUOUS)
    return alphabet


def main():
    parser = argparse.ArgumentParser(
        description="Generate strong random passwords.")
    parser.add_argument("--length", type=int, default=16,
                        help="password length (default: 16)")
    parser.add_argument("--count", type=int, default=1,
                        help="how many passwords to generate (default: 1)")
    parser.add_argument("--no-upper", action="store_true",
                        help="exclude uppercase letters")
    parser.add_argument("--no-digits", action="store_true",
                        help="exclude digits")
    parser.add_argument("--no-symbols", action="store_true",
                        help="exclude symbols")
    parser.add_argument("--no-ambiguous", action="store_true",
                        help="exclude confusing characters like l, 1, I, O, 0")
    args = parser.parse_args()

    if args.length < 4:
        print("Error: length must be at least 4.", file=sys.stderr)
        return 1
    if args.count < 1:
        print("Error: count must be at least 1.", file=sys.stderr)
        return 1

    alphabet = build_alphabet(not args.no_upper, not args.no_digits,
                              not args.no_symbols, args.no_ambiguous)
    for _ in range(args.count):
        print("".join(secrets.choice(alphabet) for _ in range(args.length)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
