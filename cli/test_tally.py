import unittest
from tally import apply


class TallyTest(unittest.TestCase):
    def test_commands(self):
        self.assertEqual(apply(0, "+"), 1)
        self.assertEqual(apply(0, "-", 5), -5)
        self.assertEqual(apply(42, "0"), 0)

    def test_unknown(self):
        with self.assertRaises(ValueError):
            apply(0, "x")


if __name__ == "__main__":
    unittest.main()
