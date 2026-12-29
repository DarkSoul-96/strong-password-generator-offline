#!/usr/bin/env python3
"""Generate strong passwords locally -- never on a website.

A password generator website sees every password it makes for you.
This tool makes them on your own machine instead: no network, no
dependencies, Python standard library only, randomness from the
operating system's secure source (the `secrets` module).

Built with AI assistance and published under Mohamed's (Dark Soul)
supervision and review -- not hand-written by him.
"""

from __future__ import annotations

import argparse
import math
import secrets
import string
import sys

# Characters people confuse when reading a password off a screen.
AMBIGUOUS = "Il1O0|`'\""

CHARSETS = {
    "lower": string.ascii_lowercase,
    "upper": string.ascii_uppercase,
    "digits": string.digits,
    "symbols": "!@#$%^&*()-_=+[]{}<>?/",
}


def build_alphabet(groups=("lower", "upper", "digits", "symbols"),
                   exclude_ambiguous: bool = False) -> str:
    """The pool of characters a password may use, in a stable order."""
    unknown = [g for g in groups if g not in CHARSETS]
    if unknown:
        raise ValueError(f"unknown character group(s): {', '.join(unknown)}")
    if not groups:
        raise ValueError("choose at least one character group")
    alphabet = "".join(CHARSETS[g] for g in groups)
    if exclude_ambiguous:
        alphabet = "".join(c for c in alphabet if c not in AMBIGUOUS)
    return alphabet


def entropy_bits(length: int, alphabet_size: int) -> float:
    """How hard the password is to guess, in bits.

    Each character multiplies the number of possibilities by the size
    of the alphabet, so the total is alphabet_size ** length, and
    bits = log2 of that. Around 80+ bits is strong for an online
    account; 100+ bits is comfortable for years.
    """
    if length <= 0 or alphabet_size <= 1:
        raise ValueError("length and alphabet size must be positive")
    return length * math.log2(alphabet_size)


def strength_label(bits: float, lang: str = "en") -> str:
    """A plain-words verdict for an entropy estimate."""
    labels = {
        "en": [(50, "weak"), (80, "fair"), (100, "strong"), (float("inf"), "very strong")],
        "ar": [(50, "ضعيفة"), (80, "مقبولة"), (100, "قوية"), (float("inf"), "قوية جدًا")],
    }
    for limit, label in labels.get(lang, labels["en"]):
        if bits < limit:
            return label
    return labels["en"][-1][1]  # pragma: no cover - inf catches all


def generate(length: int = 20,
             groups=("lower", "upper", "digits", "symbols"),
             exclude_ambiguous: bool = False,
             require_each_group: bool = True,
             randbelow=secrets.randbelow) -> str:
    """One random password.

    `require_each_group` guarantees at least one character from every
    chosen group (some sites demand a digit and a symbol). The
    guaranteed characters are placed at random positions, so the
    digit is not always first. `randbelow` is injectable for tests;
    in real use it is the OS-backed `secrets.randbelow`.
    """
    if length < 4:
        raise ValueError("length must be at least 4")
    alphabet = build_alphabet(groups, exclude_ambiguous)
    if require_each_group and length < len(groups):
        raise ValueError("length is shorter than the number of groups")

    chars: list[str] = []
    if require_each_group:
        for group in groups:
            pool = CHARSETS[group]
            if exclude_ambiguous:
                pool = "".join(c for c in pool if c not in AMBIGUOUS)
            chars.append(pool[randbelow(len(pool))])
    while len(chars) < length:
        chars.append(alphabet[randbelow(len(alphabet))])

    # Fisher-Yates shuffle with the same secure randomness, so the
    # guaranteed characters land anywhere, not at the front.
    for i in range(len(chars) - 1, 0, -1):
        j = randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]
    return "".join(chars)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate strong passwords locally, offline.")
    parser.add_argument("--length", type=int, default=20,
                        help="password length (default 20)")
    parser.add_argument("--count", type=int, default=1,
                        help="how many passwords to generate (default 1)")
    parser.add_argument("--no-symbols", action="store_true",
                        help="letters and digits only (some sites reject symbols)")
    parser.add_argument("--letters-only", action="store_true",
                        help="letters only")
    parser.add_argument("--exclude-ambiguous", action="store_true",
                        help="drop look-alike characters (I, l, 1, O, 0)")
    parser.add_argument("--lang", choices=("en", "ar"), default="en",
                        help="language of the strength note")
    args = parser.parse_args(argv)

    if args.count < 1:
        parser.error("--count must be at least 1")
    if args.letters_only:
        groups = ("lower", "upper")
    elif args.no_symbols:
        groups = ("lower", "upper", "digits")
    else:
        groups = ("lower", "upper", "digits", "symbols")

    try:
        alphabet = build_alphabet(groups, args.exclude_ambiguous)
        passwords = [generate(args.length, groups, args.exclude_ambiguous)
                     for _ in range(args.count)]
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    for password in passwords:
        print(password)

    bits = entropy_bits(args.length, len(alphabet))
    label = strength_label(bits, args.lang)
    if args.lang == "ar":
        print(f"# القوة التقديرية: {bits:.0f} بت ({label}) — احفظها في مدير كلمات سر، ما تكتبهاش في مكان مكشوف",
              file=sys.stderr)
    else:
        print(f"# estimated strength: {bits:.0f} bits ({label}) — store it in a password manager",
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
