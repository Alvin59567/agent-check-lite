import unittest
from check import compare


class TestSequence(unittest.TestCase):
    def test_good(self):
        self.assertEqual(compare(["one"], [{"name":"one"}])["status"], "PASS")

    def test_duplicate(self):
        self.assertEqual(compare(["a","b"],["a","b","b"])["changes"][0]["observed"], ["b"])

    def test_missing(self):
        self.assertEqual(compare(["a","b"],["b"])["changes"][0]["expected"], ["a"])

    def test_order(self):
        self.assertEqual(compare(["a","b"],["b","a"])["status"], "FAIL")

    def test_no_tools_expected(self):
        self.assertEqual(compare([],[])["status"], "PASS")
        self.assertEqual(compare([],["write"])["status"], "FAIL")

    def test_malformed(self):
        for value in [None, "", ["  "], [{}], ["x"]*501]:
            with self.assertRaises(ValueError):
                compare([],value)


if __name__ == "__main__":
    unittest.main()
