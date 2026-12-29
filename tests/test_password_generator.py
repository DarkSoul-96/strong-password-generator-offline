import os
import string
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from password_generator import (
    AMBIGUOUS,
    build_alphabet,
    entropy_bits,
    generate,
    strength_label,
)


class GenerateTests(unittest.TestCase):
    def test_default_length_and_charset(self):
        password = generate()
        self.assertEqual(len(password), 20)
        alphabet = build_alphabet()
        self.assertTrue(all(c in alphabet for c in password))

    def test_every_group_is_represented(self):
        for _ in range(50):
            password = generate(length=12)
            self.assertTrue(any(c in string.ascii_lowercase for c in password))
            self.assertTrue(any(c in string.ascii_uppercase for c in password))
            self.assertTrue(any(c in string.digits for c in password))
            self.assertTrue(any(c not in string.ascii_letters + string.digits
                                for c in password))

    def test_letters_only(self):
        password = generate(length=16, groups=("lower", "upper"))
        self.assertTrue(password.isalpha())

    def test_exclude_ambiguous(self):
        for _ in range(50):
            password = generate(length=24, exclude_ambiguous=True)
            self.assertFalse(any(c in AMBIGUOUS for c in password))

    def test_passwords_are_not_all_the_same(self):
        made = {generate() for _ in range(20)}
        self.assertGreater(len(made), 15)

    def test_too_short_rejected(self):
        with self.assertRaises(ValueError):
            generate(length=3)

    def test_unknown_group_rejected(self):
        with self.assertRaises(ValueError):
            generate(groups=("lower", "emoji"))

    def test_deterministic_with_injected_randomness(self):
        # randbelow always returning 0 picks the first char of every
        # pool and makes the shuffle a fixed rotation -- proof the
        # injectable hook really drives generation.
        password = generate(length=8, groups=("lower", "digits"),
                            randbelow=lambda n: 0)
        self.assertEqual(sorted(password), sorted("a0aaaaaa"))


class EntropyTests(unittest.TestCase):
    def test_entropy_math(self):
        # 10 digits-only characters: 10 * log2(10) ~= 33.2 bits.
        self.assertAlmostEqual(entropy_bits(10, 10), 33.22, places=2)
        # Doubling the length doubles the bits.
        self.assertAlmostEqual(entropy_bits(20, 62), 2 * entropy_bits(10, 62))

    def test_default_password_is_very_strong(self):
        bits = entropy_bits(20, len(build_alphabet()))
        self.assertGreater(bits, 100)
        self.assertEqual(strength_label(bits), "very strong")

    def test_labels_in_both_languages(self):
        self.assertEqual(strength_label(30), "weak")
        self.assertEqual(strength_label(90), "strong")
        self.assertEqual(strength_label(30, "ar"), "ضعيفة")
        self.assertEqual(strength_label(120, "ar"), "قوية جدًا")


class AlphabetTests(unittest.TestCase):
    def test_no_duplicate_characters(self):
        alphabet = build_alphabet()
        self.assertEqual(len(alphabet), len(set(alphabet)))

    def test_exclude_ambiguous_shrinks_alphabet(self):
        full = build_alphabet()
        trimmed = build_alphabet(exclude_ambiguous=True)
        self.assertLess(len(trimmed), len(full))
        self.assertFalse(any(c in AMBIGUOUS for c in trimmed))


if __name__ == "__main__":
    unittest.main()
